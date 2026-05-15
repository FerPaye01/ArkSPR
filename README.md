# ArkSPR - SRS Generator

ArkSPR is an intelligent assistant designed to generate Software Requirements Specification (SRS) documents. Using Gemini's reasoning capabilities, it interacts with users to extract functional and non-functional requirements and outputs a structured document.

## 📁 Project Structure

```
├── .agent/
│   ├── rules/                          # Project rules
│   └── workflows/                      # Automated workflows
│
├── src/
│   ├── orchestrator/                   # LangGraph orchestration logic
│   └── app.py                          # Streamlit frontend
│
├── requirements.txt                    # Python dependencies
└── README.md
```

## 🛠️ Tech Stack

- **LLM:** Gemini 1.5 Pro (via `google-genai`)
- **Orchestration:** LangGraph (StateGraph)
- **Structured Data:** PydanticAI
- **Frontend:** Streamlit
- **Tools:** MCP (Model Context Protocol)
- **Document Rendering:** Carbone.io
- **Diagrams:** PlantUML

## 🚀 Getting Started

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your API Key:
   ```bash
   export GEMINI_API_KEY='your_api_key_here'
   ```
4. Run the app:
   ```bash
   streamlit run src/app.py
   ```

## 🎯 Conventions

- **Language:** Python 3.12+
- **Naming:** `snake_case` for variables and functions.
- **Typing:** Use type hints and Pydantic for data validation.
- **Logs:** Use standard Python `logging`.
