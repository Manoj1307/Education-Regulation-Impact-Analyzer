import json
import logging
from modules.gemini_client import call_gemini

logger = logging.getLogger(__name__)

def analyze_impact(text):
    try:
        with open("prompts/impact.txt", "r") as f:
            prompt = f.read().format(text=text)
        response = call_gemini(prompt)
        return json.loads(response) if response else None
    except Exception as e:
        logger.error(f"Impact Analysis Error: {e}")
        return None

def analyze_timeline(text):
    try:
        with open("prompts/timeline.txt", "r") as f:
            prompt = f.read().format(text=text)
        response = call_gemini(prompt)
        return json.loads(response) if response else None
    except Exception as e:
        logger.error(f"Timeline Analysis Error: {e}")
        return None