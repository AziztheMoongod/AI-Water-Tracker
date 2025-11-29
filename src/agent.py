import os
from dotenv import load_dotenv
from groq import Groq

# Load .env
load_dotenv()
GROQ_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_KEY:
    raise ValueError("GROQ_API_KEY not found in environment variables. Please check your .env file.")

# Initialize Groq client
client = Groq(api_key=GROQ_KEY)

class WaterIntakeAgent:
    def __init__(self):
        self.history = []

    def analyse_intake(self, intake_ml):
        prompt = f"""
        You are a hydration assistant. The user has consumed {intake_ml} ml of water today.
        Provide hydration status and advice on whether they need to drink more water.
        """

        # Send prompt to Groq LLaMA model
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",  # You can change to llama3-8b-8192 for cheaper/faster
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

if __name__ == "__main__":
    agent = WaterIntakeAgent()
    intake_ml = 1500
    feedback = agent.analyse_intake(intake_ml)
    print(f"Hydration analysis: {feedback}")
