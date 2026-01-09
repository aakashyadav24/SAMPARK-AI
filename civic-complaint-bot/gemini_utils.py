import os
import json
import google.generativeai as genai

def extract_details_with_gemini(transcript):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return {"error": "GEMINI_API_KEY not set"}

    genai.configure(api_key=api_key)

    schema = {
        "name": None,
        "house_number": None,
        "area_name": None,
        "issue_category": None,
        "complaint_details": None
    }

    prompt = f"Extract complaint details and return JSON only:\n{json.dumps(schema)}\nText:\n{transcript}"

    model = genai.GenerativeModel("gemini-2.5-flash-preview-09-2025")
    response = model.generate_content(prompt)

    return json.loads(response.text)