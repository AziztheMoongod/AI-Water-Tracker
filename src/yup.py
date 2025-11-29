from dotenv import load_dotenv
from pathlib import Path
import os

print(f"Current directory: {os.getcwd()}")
print(f"agent.py location: {Path(__file__).parent}")

env_path = Path(__file__).parent.parent / '.env'
print(f"Looking for .env at: {env_path}")
print(f".env exists: {env_path.exists()}")

load_dotenv()
print(f"API Key found: {os.getenv('OPENAI_API_KEY') is not None}")
