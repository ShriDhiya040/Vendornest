import google.generativeai as genai
from app.core.config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

models = genai.list_models()

for model in models:
    print(model.name)

    if hasattr(model, "supported_generation_methods"):
        print(
            "Methods:",
            model.supported_generation_methods
        )

    print("-" * 50)