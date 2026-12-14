import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
def call_llm(user_prompt : str, system_prompt : str = None, temperature: float = 0.2) -> str:
    model_id = "gemini-3.5-flash-lite"
    config=types.GenerateContentConfig(
        system_instruction=system_prompt,
        temperature=temperature,
        automatic_function_calling=types.AutomaticFunctionCallingConfig(
            disable=True)
    )
    try:
        response=client.models.generate_content(
            model=model_id,
            contents=user_prompt,
            config=config
        )
        return response.text
    except Exception as e:
        return f"Error calling Gemini API: {e}"
