import asyncio
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv(override=True)

api_key = os.getenv('GEMINI_API_KEY')

client = genai.Client(api_key=api_key)

base_config = types.GenerateContentConfig(
    system_instruction="You are a elementary teacher.",
    temperature=0.5
)

async def ask_teacher(prompt: str) -> str:
    response = await client.aio.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=base_config
    )
    print(response.text)
    return response


async def main():
    prompt1 = "What is a cow"
    prompt2 = "How does a pig sound"

    try:
        task1 = asyncio.create_task(ask_teacher(prompt1))
        task2 = asyncio.create_task(ask_teacher(prompt2))
        

    except Exception as e:
        print("Error: ",e)
    

asyncio.run(main())

