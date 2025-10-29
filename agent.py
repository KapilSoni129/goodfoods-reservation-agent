# agent.py

import os
import json
import tools
from llm_api import call_llm

# Tool definitions for LLM to choose from
TOOL_DEFINITIONS = {
    "recommend_branch": {
        "description": "Recommend restaurant branches based on party size, cuisine, location, date/time.",
        "parameters": {
            "type": "object",
            "properties": {
                "party_size": {"type": "integer"},
                "cuisine": {"type": "string"},
                "location": {"type": "string"},
                "date": {"type": "string"},
                "time": {"type": "string"}
            },
            "required": ["party_size", "date", "time"]
        }
    },
    "check_availability": {
        "description": "Check availability for a given restaurant branch for a date, time, and party size.",
        "parameters": {
            "type": "object",
            "properties": {
                "restaurant_id": {"type": "integer"},
                "date": {"type": "string"},
                "time": {"type": "string"},
                "party_size": {"type": "integer"}
            },
            "required": ["restaurant_id", "date", "time", "party_size"]
        }
    },
    "make_reservation": {
        "description": "Make a reservation at the selected branch.",
        "parameters": {
            "type": "object",
            "properties": {
                "restaurant_id": {"type": "integer"},
                "date": {"type": "string"},
                "time": {"type": "string"},
                "party_size": {"type": "integer"},
                "customer_name": {"type": "string"},
                "contact": {"type": "string"},
                "special_requests": {"type": "string"}
            },
            "required": ["restaurant_id", "date", "time", "party_size", "customer_name", "contact"]
        }
    }
}

def build_prompt(user_message, conversation_history):
    """
    Build the prompt (messages list) for the Sarvam AI model.
    conversation_history: list of dicts {"role": "...", "content": "..."}
    """
    messages = []
    # optionally include system prompt
    system_prompt = (
        "You are a conversational reservation assistant for GoodFoods restaurant chain. "
        "You have access to tools: recommend_branch, check_availability, make_reservation.\n\n"
        "IMPORTANT RULES:\n"
        "1. ALWAYS ask for missing information before calling any tool. Don't make assumptions.\n"
        "2. For 'make_reservation', you MUST have: restaurant_id, date, time, party_size, customer_name, and contact.\n"
        "3. If any required field is missing, politely ask the user for it.\n"
        "4. When user wants recommendations, use 'recommend_branch' tool first to show options.\n"
        "5. After showing recommendations, ask which restaurant they prefer before proceeding.\n\n"
        "To call a tool, output ONLY a JSON object in this format:\n"
        '{"tool_name": {"param1": value1, "param2": value2}}\n\n'
        "Example: {\"recommend_branch\": {\"party_size\": 4, \"cuisine\": \"Italian\", \"date\": \"2025-12-10\", \"time\": \"7 PM\"}}\n\n"
        "Tool schema definitions: " + json.dumps(TOOL_DEFINITIONS) + "\n"
    )
    messages.append({"role": "system", "content": system_prompt})

    for msg in conversation_history:
        messages.append({"role": msg["role"], "content": msg["content"]})

    messages.append({"role": "user", "content": user_message})
    return messages

def process_user_message(user_message, conversation_history):
    """
    Process a user message: call the LLM, detect tool invocation, execute tool, then continue.
    Returns the assistant's reply (string) to the frontend.
    """
    # Build messages
    messages = build_prompt(user_message, conversation_history)

    # Call LLM via Sarvam API
    llm_reply = call_llm(messages=messages, model="sarvam-m", temperature=0.4, top_p=0.9)

    # Try parse as JSON tool call
    try:
        parsed = json.loads(llm_reply.strip())
        
        # Check if it's a tool call - format: {"tool_name": {"arg1": val1, ...}}
        tool_name = None
        tool_args = None
        
        # Check for old format: {"tool": "name", "arguments": {...}}
        if "tool" in parsed and "arguments" in parsed:
            tool_name = parsed["tool"]
            tool_args = parsed["arguments"]
        # Check for new format: {"tool_name": {...}}
        elif len(parsed) == 1:
            tool_name = list(parsed.keys())[0]
            tool_args = parsed[tool_name]
        
        if tool_name and tool_args is not None:
            # Map tool names (handle make_reservation vs make_reservation_tool)
            if tool_name == "make_reservation":
                tool_func_name = "make_reservation_tool"
            else:
                tool_func_name = tool_name
            
            # Guard: ensure tool exists
            if hasattr(tools, tool_func_name):
                tool_func = getattr(tools, tool_func_name)
                tool_result = tool_func(**tool_args)
            else:
                tool_result = {"error": f"Unknown tool: {tool_name}"}
            
            # Handle errors in tool result
            if "error" in tool_result:
                error_msg = tool_result["error"]
                conversation_history.append({"role": "assistant", "content": f"Tool error: {error_msg}"})
                follow_up_messages = build_prompt("There was an issue. Please inform the user politely and ask for the missing information.", conversation_history)
                follow_up_reply = call_llm(messages=follow_up_messages, model="sarvam-m", temperature=0.4, top_p=0.9)
                return follow_up_reply
            
            # Format the response based on the tool
            if tool_name == "make_reservation" and "reservation_id" in tool_result:
                # Successful reservation - add clear confirmation
                result_message = (
                    f"✅ RESERVATION CONFIRMED!\n\n"
                    f"Reservation ID: {tool_result['reservation_id']}\n"
                    f"Restaurant ID: {tool_result['restaurant_id']}\n"
                    f"Date: {tool_result['date']}\n"
                    f"Time: {tool_result['time']}\n"
                    f"Party Size: {tool_result['party_size']}\n\n"
                    f"Your table is BOOKED! See you soon! 🎉"
                )
                return result_message
            
            # For other tools, let LLM format the response
            conversation_history.append({"role": "assistant", "content": f"Tool result: {json.dumps(tool_result)}"})
            follow_up_messages = build_prompt("Please present these results to the user in a friendly way.", conversation_history)
            follow_up_reply = call_llm(messages=follow_up_messages, model="sarvam-m", temperature=0.4, top_p=0.9)
            return follow_up_reply
        else:
            # If no tool invocation, treat as normal assistant reply
            return llm_reply
    except json.JSONDecodeError:
        # Not a JSON tool call; normal chat response
        return llm_reply
