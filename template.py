import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s')

project_root = "Rag_token_aware"

list_of_files = [
    f"{project_root}/app/__init__.py",
    f"{project_root}/app/main.py",
    f"{project_root}/app/loader.py",
    f"{project_root}/app/cleaner.py",
    f"{project_root}/app/chunker.py",
    f"{project_root}/app/embedder.py",
    f"{project_root}/app/retriever.py",
    f"{project_root}/app/prompt.py",
    f"{project_root}/data/__init__.py",
    f"{project_root}/data/docs.txt",
    f"{project_root}/index/.gitkeep",
    f"{project_root}/index/faiss.index",
    f"{project_root}/config.py",
    f"{project_root}/requirements.txt",
    f"{project_root}/README.md",
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir = filepath.parent

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory: {filedir}")

    # Create files if missing or empty
    if (not filepath.exists()) or (filepath.stat().st_size == 0):
        # For binary-looking file like faiss.index, create empty binary file
        if filepath.name.endswith(".index"):
            with open(filepath, "wb") as f:
                pass
        else:
            with open(filepath, "w", encoding="utf-8") as f:
                # Add minimal content for some key files
                if filepath.name == "README.md":
                    f.write("# pythonrag_token_aware\n\nProject generated structure.\n")
                elif filepath.name == "requirements.txt":
                    f.write("# Add project dependencies here\n")
                elif filepath.name == "config.py":
                    f.write("# Configuration variables\n")
                elif filepath.name == "docs.txt":
                    f.write("")  # keep empty
                elif filepath.suffix == ".py":
                    f.write("# Auto-generated file\n")
        logging.info(f"Created file: {filepath}")
    else:
        logging.info(f"{filepath.name} already exists and has content.")

print("\nStructure created successfully!")
