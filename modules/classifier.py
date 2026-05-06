import json
import logging
from modules.gemini_client import call_gemini

logger = logging.getLogger(__name__)

def classify_document(text):
    """
    Loads classify.txt, formats it, and returns a parsed dictionary.
    """
    try:
        # 1. Load the prompt template
        with open("prompts/classify.txt", "r") as f:
            template = f.read()
        
        # 2. Format with the document text
        prompt = template.format(text=text)
        
        # 3. Use your existing call_gemini to get the raw response
        response_text = call_gemini(prompt)
        
        # 4. Convert the string to a Python Dictionary
        if response_text:
            return json.loads(response_text)
            
    except FileNotFoundError:
        logger.error("prompts/classify.txt not found.")
    except json.JSONDecodeError:
        logger.error("Gemini output was not valid JSON for classification.")
    except Exception as e:
        logger.error(f"Error in classify_document: {e}")
        
    return None

def summarize_document(text):
    """
    Loads summarize.txt, formats it, and returns a parsed dictionary.
    """
    try:
        # 1. Load the prompt template
        with open("prompts/summarize.txt", "r") as f:
            template = f.read()
        
        # 2. Format with the document text
        prompt = template.format(text=text)
        
        # 3. Use your existing call_gemini
        response_text = call_gemini(prompt)
        
        # 4. Convert to Python Dictionary
        if response_text:
            return json.loads(response_text)
            
    except FileNotFoundError:
        logger.error("prompts/summarize.txt not found.")
    except json.JSONDecodeError:
        logger.error("Gemini output was not valid JSON for summarization.")
    except Exception as e:
        logger.error(f"Error in summarize_document: {e}")
        
    return None