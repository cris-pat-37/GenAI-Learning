# GenAI-Learning

This repository contains Python scripts demonstrating basic Generative AI applications using the Groq API via the OpenAI Python SDK.

## Features

- **Interactive Chatbot (`main.py`)**: A CLI chatbot using the `llama-3.1-8b-instant` model.
- **File Summarizer (`summarizer.py`)**: Reads text from `notes.txt`, generates a summary using LLM, and saves it to `summary.txt`.

## Prerequisites

- Python 3.8+
- Groq API Key

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/cris-pat-37/GenAI-Learning.git
   cd GenAI-Learning
   ```

2. **Install dependencies**
   ```bash
   pip install openai python-dotenv
   ```

3. **Configure Environment Variables**
   Create a `.env` file in the root directory and add your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Usage

### Running the Chatbot
Start an interactive terminal chat session:
```bash
python main.py
```
- Enter your questions or messages.
- Type `exit` to end the session.

### Running the Text Summarizer
1. Add the text you want to summarize into `notes.txt`.
2. Execute the summarizer script:
   ```bash
   python summarizer.py
   ```
3. The summary will be saved to `summary.txt`. You will be prompted to display the summary in the console.