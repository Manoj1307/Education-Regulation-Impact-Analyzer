import pymupdf as pf
import requests
from bs4 import BeautifulSoup
from modules.preprocessor import clean_text
def extract_text_from_pdf(file):
    doc = pf.open(stream=file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return clean_text(text)

def extract_text_from_url(url):
    response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
    soup = BeautifulSoup(response.text, "html.parser")
    paragraphs = soup.find_all("p")
    text = " ".join([p.get_text() for p in paragraphs])
    return text