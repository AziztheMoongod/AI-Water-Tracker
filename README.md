🚰 AI-Powered Water Intake Tracker

A smart hydration tracking system built with FastAPI, Streamlit, and an optional AI agent.
It allows users to log daily water intake, track hydration history, and interact with an intelligent assistant that helps analyze patterns and suggest improvements.

📌 Features

✔ Log water intake (ml) through FastAPI or Streamlit

✔ Daily & historical water consumption tracking

✔ SQLite database for storage

✔ Interactive Streamlit dashboard

✔ AI Agent (LangChain/OpenAI/Groq) for recommendations

✔ Clean backend architecture with /src folder structure

📁 Project Structure
New_water_tracker/
│
├── src/
│   ├── api.py              # FastAPI backend
│   ├── database.py         # SQLite DB + table creation
│   ├── models.py           # Pydantic models
│   ├── utils.py            # Helper functions
│   ├── agent.py            # AI agent logic (optional)
│   ├── dashboard.py        # Streamlit app
│
├── data/                   # Local database files (auto-created)
│
├── requirements.txt        # Project dependencies
├── README.md               # Documentation
├── .gitignore              # Ignored files (env, cache, etc.)
└── LICENSE                 # License (optional)

🛠 Installation
1. Clone the repository
git clone <your-repo-url>
cd New_water_tracker

2. Create a virtual environment
conda create -n water python=3.11
conda activate water

3. Install dependencies
pip install -r requirements.txt

4. Add your .env file

Create a .env file in the project root:

OPENAI_API_KEY=your_key_here
GROQ_API_KEY=your_key_here

🚀 How to Run
Start the FastAPI backend
uvicorn src.api:app --reload


API will run at:
👉 http://127.0.0.1:8000

Start the Streamlit dashboard
streamlit run src/dashboard.py


Dashboard will run at:
👉 http://localhost:8501

📡 API Endpoints
POST /intake

Log water intake:

{
  "date": "2025-11-28",
  "intake_ml": 500
}

GET /history

Fetch all logged intake entries.

🤖 AI Agent (Optional)

The agent can:

Analyze your drinking habits

Suggest hydration goals

Identify dehydration risk patterns

Powered by LangChain + OpenAI/Groq.



🔒 Security

.env is ignored

No API keys are committed

Project uses safe file handling & validation



