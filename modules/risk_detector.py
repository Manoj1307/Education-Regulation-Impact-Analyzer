import json
import logging
from modules.gemini_client import call_gemini
import re
logger = logging.getLogger(__name__)

def detect_risks(text):
    try:
        # Part 1: Standard Risk Detection
        with open("prompts/risk.txt", "r") as f:
            prompt = f.read().format(text=text)
        response = call_gemini(prompt)
        return json.loads(response) if response else {}
    except Exception as e:
        logger.error(f"Standard Risk Error: {e}")
        return {}
def get_pros_cons(text):
    try:
        # Part 2: Generate Pros/Cons (Secondary Logic)
        with open("prompts/pros_cons.txt", "r") as g:
            pc_prompt = g.read().format(text=text)
        pc_response = call_gemini(pc_prompt)
        if pc_response:
            # Use regex to extract only the JSON part to avoid the '\n "pros"' error
            match = re.search(r'\{.*\}', pc_response, re.DOTALL)
            if match:
                return json.loads(match.group(0))
    except Exception as e:
        logger.error(f"Risk Detection Error: {e}")
        return None
        