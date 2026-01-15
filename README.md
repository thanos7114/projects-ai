# Local LLM Chat App (Ollama + Streamlit)

This is a **minimal** local chat app built with **Python**, **Streamlit**, and **Ollama**.

- Uses a **small local model** (default: `deepseek-r1`).
- No paid APIs or external cloud services.
- Keeps **chat history** in your current browser session.

---

## 1. Prerequisites

- **Python 3.10+** (recommended)
- **Ollama** installed locally  
  - Download / install from the Ollama website: `https://ollama.com`
- A small model pulled locally, for example:

```bash
ollama pull deepseek-r1
```

Make sure the Ollama server is running (the app will try to call it via the local API):

```bash
ollama serve
```

---

## 2. Install Python dependencies

From the project directory (`/Users/koushikavula/Desktop/Cursor`):

```bash
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 3. Run the Streamlit app

From the same directory (with the virtual environment activated):

```bash
streamlit run app.py
```

Then open the URL Streamlit prints in your terminal (usually `http://localhost:8501`).

You should see:

- A title: **Local LLM Chat**
- A short caption explaining it uses Ollama and `deepseek-r1`
- A chat-style interface with:
  - An initial assistant greeting
  - A text box at the bottom to type your message

Type your prompt and press Enter to get a response from the local model.

---

## 4. Notes and customization

- **Model name**
  - The default model name is set in `app.py` as:
    - `MODEL_NAME = "deepseek-r1"`
  - You can change it to any other locally available Ollama model (e.g. `"llama3.2"`), but make sure you:
    - Pull it first: `ollama pull llama3.2`
    - Update `MODEL_NAME` in `app.py`.

- **No paid APIs**
  - The app only talks to your local Ollama server.
  - There are no external or paid API calls.

- **Code comments**
  - `app.py` includes comments that explain:
    - How the chat history is stored
    - How the Ollama call works
    - How the Streamlit UI is wired together

