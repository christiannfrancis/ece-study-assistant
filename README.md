# ECE Study Assistant

A local Retrieval-Augmented Generation (RAG) chatbot designed to help Electrical and Computer Engineering students study course material using their own notes and documents.

## Features

* Local LLM inference using Ollama
* Retrieval-Augmented Generation (RAG)
* Vector database storage with ChromaDB
* Supports custom notes and PDFs
* No API costs or cloud dependencies
* Runs entirely on local hardware

## Tech Stack

* Python
* Ollama
* Llama 3.2 1B
* LangChain
* ChromaDB
* Sentence Transformers

## How It Works

1. Course materials are placed in the `data` directory.
2. `rag.py` processes the documents and creates embeddings.
3. ChromaDB stores the vector representations.
4. `app.py` retrieves relevant content based on user questions.
5. Ollama generates responses using the retrieved context.

## Example Questions

* Explain Kirchhoff's Voltage Law.
* What is the RC time constant?
* Summarize lecture 4.
* Explain capacitors in DC circuits.

## Future Improvements

* Streamlit web interface
* Citation support
* Multi-course support
* Quiz generation mode
* Conversation history and memory

## Project Motivation

This project was built to explore local large language models, retrieval-augmented generation, and AI applications for engineering education.
