# Auto-generated file
# app/loader.py

def load_text_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def load_documents(file_path):
    text = load_text_file(file_path)
    return [text]  # returning list for pipeline consistency