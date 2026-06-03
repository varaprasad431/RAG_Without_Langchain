# Auto-generated file
# app/cleaner.py

import re

def clean_text(text):
    # remove extra whitespace
    text = re.sub(r"\s+", " ", text)

    # remove unwanted symbols but keep useful ones
    text = re.sub(r"[^\w\s\-\:\@\.\/]", "", text)

    return text.strip().lower()


def clean_documents(docs):
    return [clean_text(d) for d in docs]