    
# AI HR Assistant (RAG)

This project implements a Retrieval-Augmented Generation (RAG) system that answers HR policy questions based on PDF documents.

## Project Structure

hr_rag_assistant/
│
├── hr_policies_dataset/
│   ├── Work From Home Policy.pdf
│   ├── Casual Leave Policy.pdf
│   ├── Sick Leave Policy.pdf
│   ├── Office Working Hours Policy.pdf
│   └── Code of Conduct Policy.pdf
│
├── build_vector_store.py
├── hr_assistant.py
├── requirements.txt
└── README.md

Place the HR policy PDFs inside the `hr_policies_dataset` folder.

## Installation

Install dependencies:

pip install -r requirements.txt

Set your OpenAI API key:

export OPENAI_API_KEY="your_api_key_here"

## Step 1: Build Vector Database

python build_vector_store.py

This will:
- Load PDFs
- Split them into chunks
- Generate embeddings
- Store them in a FAISS vector database

## Step 2: Run the Assistant

python hr_assistant.py

Example questions:

How many days per week can employees work from home?
How many casual leaves are allowed per year?
What are the standard office working hours?
When is a medical certificate required?

## Architecture

1. Load HR policy PDFs
2. Split text into chunks
3. Generate embeddings
4. Store embeddings in FAISS vector database
5. Retrieve relevant chunks for user queries
6. Use an LLM to generate answers from retrieved content
