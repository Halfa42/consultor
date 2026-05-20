from google import genai
from google.genai import types

from app.config import settings
from app.prompt_builder import SYSTEM_INSTRUCTION, build_prompt
from app.utils import clean_sql_response


def translate(question: str, schema: str) -> str:
    client = genai.Client(api_key=settings.GEMINI_API_KEY)

    prompt = build_prompt(question, schema)

    response = client.models.generate_content(
        model=settings.GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.1,
            system_instruction=SYSTEM_INSTRUCTION,
        ),
    )

    if not response.text:
        raise RuntimeError("El modelo no devolvio una respuesta valida.")

    return clean_sql_response(response.text)