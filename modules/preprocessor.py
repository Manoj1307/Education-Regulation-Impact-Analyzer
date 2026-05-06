import re

def clean_text(raw):
    # 1. Collapse 3 or more newlines into exactly two
    text = re.sub(r'\n{3,}', '\n\n', raw)
    
    # 2. Strip page number patterns (e.g., "Page 1 of 10", "Page 5/12")
    page_pattern = r'(?i)Page\s+\d+\s+(of|/)\s+\d+'
    text = re.sub(page_pattern, '', text)
    
    # 3. Remove watermark artifacts
    watermarks = r'(?i)(CONFIDENTIAL|DRAFT|INTERNAL USE ONLY)'
    text = re.sub(watermarks, '', text)
    
    return text.strip()

def chunk_text(text, max_chars=20000):
    """
    Splits text into chunks based on sentence boundaries with a 200-char overlap.
    """
    # Split by period followed by a space to respect sentence boundaries
    sentences = text.split('. ')
    chunks = []
    current_chunk = ""
    last_sentence = ""

    for sentence in sentences:
        # Add the period back since split() removes it
        sentence_with_punct = sentence + ". " if not sentence.endswith('.') else sentence
        
        # Check if adding this sentence exceeds the limit
        if len(current_chunk) + len(sentence_with_punct) > max_chars:
            chunks.append(current_chunk.strip())
            
            # Start new chunk with overlap
            # Using the last sentence from previous chunk to maintain context
            overlap = last_sentence if len(last_sentence) <= 200 else last_sentence[:200]
            current_chunk = overlap + " " + sentence_with_punct
        else:
            current_chunk += sentence_with_punct
        
        last_sentence = sentence_with_punct

    # Append the final remaining chunk
    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks