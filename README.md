# GoodFoods Reservation Assistant

## Overview  
This project builds a conversational reservation agent for the restaurant chain *GoodFoods*. It allows users to chat, get restaurant recommendations, and make bookings through an AI-driven interface.

## Stack & Components  
- Python 3.x 
- Frontend: [Streamlit](https://streamlit.io)  
- LLM: Using a base model such as Llama-3.3-8B (or similar)  
- Custom tool-calling architecture: agent decides when to call tools like `recommend_branch`, `check_availability`, `make_reservation`  
- Data: ~50 restaurant locations with varied capacities, cuisines, and locations  
- Conversation state handled via Streamlit session state  
- Modular codebase: `db.py`, `tools.py`, `agent.py`, `app.py`, `data/restaurants.csv`

## Setup Instructions  
1. Clone the repo.  
2. Create a virtual environment:  
```bash
python -m venv venv  
source venv/bin/activate  # on Linux/Mac  
# or venv\Scripts\activate on Windows
```
3. Install dependencies:
```bash
pip install -r requirements.txt  
```
4. Populate the restaurants dataset (data/restaurants.csv) and initialize availability (via db.py).
5. Configure your LLM API credentials (e.g., environment variable or config file).
6. Run the app:
```bash
streamlit run app.py  
```
7. Interact with the chat UI, ask for recommendations (e.g., “We are 4 people tomorrow at 8pm in South Delhi, Indian cuisine”), choose reservation, etc.

## Prompt Engineering & Conversation Design

- The agent uses a base prompt (prompts/base_prompt.txt) that defines available tools, expected flow, and rules.
- It passes tool-definitions to the LLM, so the model can decide to call a tool (in JSON format) rather than us hardcoding.
- Example of tool call in conversation:
```json
{"tool": "recommend_branch", "arguments": {"party_size":4, "cuisine":"Indian", "location":"South Delhi", "date":"2025-11-05", "time":"20:00"}}
```
- After tool execution, the result is passed back to the agent which continues the conversation, possibly calling further tools (e.g., check_availability, make_reservation).
- Conversation flows include greetings, collecting booking details, offering recommendations, booking confirmation, optional upsell offers, and post-visit feedback flows.


## Example User Journeys

1. Simple reservation:

- User: “We are 2 for dinner tomorrow at 7pm, Italian cuisine, Mumbai.”
- Bot calls recommend_branch, returns 2 options.
- User selects one.
- Bot calls check_availability, then make_reservation.
- Bot confirms booking with details.

2. Modification / Cancellation:

- User: “Actually, change to 4 people at 8pm.”
- Bot recognises intent to modify, calls modify_reservation tool.
- Bot confirms modification.

3. No availability:

- Bot finds no available slot for given time.
- Bot asks: “Would you be open to 8:15pm or a different branch?”
- User picks alternate.
- Bot proceeds with new booking.

## Assumptions & Limitations

- This MVP uses an in-memory availability model initialized at startup; in production you’d integrate a live booking system.

- Multilingual support is basic; advanced language nuances or voice interface not included yet.

- Upsell features, loyalty programme, and large-group bookings (20+ people) are placeholders for future enhancement.

- Tool-calling is simplified; we assume LLM reliably outputs the exact JSON structure.

## Future Enhancements

- Integrate voice channel (WhatsApp or phone) and multilingual support (Hindi + regional language).

- Add dynamic pricing or premium table upsell.

- Introduce loyalty programme and memory of user preferences (dietary restrictions, favourite branch).

- Add analytics dashboard for operations: bookings via bot vs phone, no-show metrics, upsell revenue.

- Scale to other verticals: event booking, hotel restaurant, catering.
