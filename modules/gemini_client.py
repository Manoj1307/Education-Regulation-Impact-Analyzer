import os
import re
import logging
from dotenv import load_dotenv
from google import genai
from groq import Groq
load_dotenv()
logger = logging.getLogger(__name__)

# Initialize Client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Use llama-3.3-70b-versatile for better JSON output stability
MODEL_ID = "llama-3.1-8b-instant"

def call_gemini(prompt):
    """
    Summarizes content using the high-stability llama-3.3-70b-versatile.
    """
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model=MODEL_ID,
            temperature=0.1, # Low temperature for regulatory accuracy
            stream=False,
        )
        raw_output = chat_completion.choices[0].message.content
        # This regex is a 'Safety Net' that extracts only the text between the first { and last }
        json_match = re.search(r'(\{.*\}|\[.*\])', raw_output, re.DOTALL)
        if json_match:
            return json_match.group(0)
        return raw_output.strip()

    except Exception as e:
        print(f"Groq API Error: {e}")
        return None