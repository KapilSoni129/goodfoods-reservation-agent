# llm_api.py
import os
import requests
import streamlit as st

# Try to load from Streamlit secrets first (for deployment), then fall back to .env (for local dev)
try:
    API_KEY = st.secrets["SARVAM_API_KEY"]
except (FileNotFoundError, KeyError):
    from dotenv import load_dotenv
    load_dotenv()
    API_KEY = os.getenv("SARVAM_API_KEY")

SARVAM_API_BASE = "https://api.sarvam.ai"

def call_llm(messages, model="sarvam-m", temperature=0.5, top_p=1.0, max_tokens=512):
    """
    Calls Sarvam AI chat/completion endpoint.
    messages: list of dicts { "role": "user"/"assistant"/"system", "content": "..."}
    model: model name (e.g., "sarvam-m", "sarvam-1")
    Returns the assistant's response content (string) or structured JSON for tool call.
    """
    url = f"{SARVAM_API_BASE}/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "top_p": top_p,
        "max_tokens": max_tokens
    }
    resp = requests.post(url, json=payload, headers=headers)
    resp.raise_for_status()
    result = resp.json()
    # assume result["choices"][0]["message"]["content"] gives response
    return result["choices"][0]["message"]["content"]
