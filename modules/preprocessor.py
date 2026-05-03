def clean_text(text):
    lines = text.split("\n")
    cleaned = []
    for line in lines:
        line = line.strip()
        if len(line) > 3:
            cleaned.append(line)
    return " ".join(cleaned)