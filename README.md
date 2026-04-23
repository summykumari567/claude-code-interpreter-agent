# Claude Tool-Use Code Interpreter Agent

## 🚀 Overview

This project builds a **code interpreter agent** using Anthropic Claude with tool usage capability. The agent can execute Python code, read files, and write files dynamically.

---

## 🧠 Features

* Tool-based agent (run_python, read_file, write_file)
* Executes Python in sandboxed subprocess
* Supports multi-step reasoning loop
* Self-correcting agent behavior
* Handles file operations dynamically

---

## 🏗️ Tech Stack

* Python
* Anthropic Claude API
* Subprocess execution

---

## 📂 Project Structure

claude-code-interpreter-agent/
│── main.py
│── tools.py
│── requirements.txt
│── README.md

---

## ⚙️ Setup Instructions

### 1. Clone Repository

git clone https://github.com/summykumari567/claude-code-interpreter-agent.git
cd claude-code-interpreter-agent

### 2. Install Dependencies

pip install -r requirements.txt

### 3. Set API Key

Linux / Mac:
export ANTHROPIC_API_KEY=your_api_key

Windows:
setx ANTHROPIC_API_KEY "your_api_key"

### 4. Run Application

python main.py

---

## 💬 Example

**Input**
Create a Python script to calculate factorial

**Output**
Agent generates code → runs it → returns result

---

## 🔥 How It Works

1. User gives task
2. Claude decides which tool to use
3. Tool executes (Python/file ops)
4. Result returned to model
5. Loop continues until final answer

---

## 💡 Real Use Case

**AI Code Assistant**

* Automates coding tasks
* Debugs and executes code
* Generates files dynamically

---

## 📌 Future Improvements

* Add Docker sandbox for better security
* Add memory (MongoDB)
* Add UI (Streamlit)
* Deploy as API

---

## 👨‍💻 Author

Summy Kumari
