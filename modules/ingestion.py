import pymupdf as pf
import requests
from bs4 import BeautifulSoup

def extract_text_from_pdf(file_path):
    """
    Opens the PDF using the file path string. 
    Using 'with' ensures the document is closed automatically.
    """
    text = ""
    try:
        # Since app.py passes "temp.pdf", pf.open(file_path) is correct
        with pf.open(file_path) as doc:
            for page in doc:
                text += page.get_text()
        return text
    except Exception as e:
        print(f"Error extracting PDF: {e}")
        return ""

def extract_text_from_url(url):
    """
    Fetches content from a URL and extracts paragraph text.
    """
    try:
        # Added a timeout to prevent the app from hanging
        response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=10)
        response.raise_for_status() # Check for 404 or 500 errors
        
        soup = BeautifulSoup(response.text, "html.parser")
        
        # Remove script and style elements from the search
        for script_or_style in soup(["script", "style"]):
            script_or_style.decompose()

        paragraphs = soup.find_all("p")
        text = " ".join([p.get_text().strip() for p in paragraphs])
        
        # Basic cleanup for URL text
        return " ".join(text.split()) 
    except Exception as e:
        print(f"Error fetching URL: {e}")
        return ""