# pythonrag_token_aware

Project generated structure.
# Token-Aware RAG from Scratch (No LangChain)

## Overview

This project implements a Retrieval-Augmented Generation (RAG) pipeline from scratch using plain Python. It demonstrates how to build a grounded AI system without relying on orchestration frameworks.

## Features

* Document loading, cleaning, and chunking
* Overlap-based chunking strategy
* Embedding generation using SentenceTransformers
* Vector search using FAISS
* Token-aware context selection
* Grounded prompting with citations
* CLI interface for querying

## Pipeline

Load → Clean → Chunk → Embed → Store → Retrieve → Token Filter → Prompt → Answer

## Key Design Decisions

* Token budgeting to avoid context overflow
* Hybrid thinking (can extend with keyword filters)
* Separation of concerns (modular design)
* Grounded answers with traceable chunks

## Why No LangChain?

This project is intentionally built without frameworks to:

* Understand internal RAG mechanics
* Debug retrieval and prompting issues
* Gain control over performance and design decisions

## Future Improvements

* Add keyword + vector hybrid search
* Add metadata filtering (SQL)
* Integrate real LLM API
* Add evaluation metrics
