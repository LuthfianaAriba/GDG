import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import get_stock

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def run_agent(user_msg: str) -> str:
    resp = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_msg,
        config=types.GenerateContentConfig(
            tools=[get_stock],
            system_instruction="Kamu asisten belanja warung. Gunakan tool untuk data, jangan mengarang angka.",
        ),
    )
    return resp.text

if __name__ == "__main__":
    print(run_agent("Modal saya Rp500 ribu, belanja apa dulu?"))