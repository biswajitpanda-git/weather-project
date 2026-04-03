# AI-Powered Weather Insight System

This project demonstrates how to build a GenAI-powered REST API using **Google Gemini**, **LangChain**, and **FastAPI**. It extracts specific weather properties (like temperature, humidity, wind speed) from natural language descriptions.

A key feature of this repository is that it provides **two independent backend implementations** for comparison and learning:
1. **LangServe Backend:** Uses LangChain's native `langserve` library for automatic route generation.
2. **Manual FastAPI Backend:** Uses standard FastAPI routing and Pydantic models for explicit control over the endpoints.

---

## Tech Stack

* **LLM:** Google Gemini (`gemini-2.5-flash`)
* **Orchestration:** LangChain (`ChatPromptTemplate`, `StrOutputParser`)
* **Framework:** FastAPI
* **API Deployment:** LangServe, Uvicorn
* **Frontend:** React + Vite (Refer to the `weather-frontend` directory)

---

## Repository Structure

```text
weather-project/
├── backend-with-langserve/    # LangServe implementation (Port 8000)
│   ├── .env                   # Environment variables (Add your Gemini API key here)
│   ├── main.py                # LangServe route logic
│   └── requirements.txt       # Backend dependencies
├── backend-without-langserve/ # Manual FastAPI implementation (Port 9000)
│   ├── .env                   
│   ├── main.py                # Pydantic + standard POST route logic
│   └── requirements.txt       
└── weather-frontend/          # React + Vite UI
    ├── src/
    ├── package.json
    └── vite.config.js
