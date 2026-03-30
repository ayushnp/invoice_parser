from google import genai
from google.genai import types
import base64, json, os

client = genai.Client(api_key=os.environ["GEMINI_KEY"])

def extract_invoice(pdf_bytes: bytes) -> dict:
    b64 = base64.b64encode(pdf_bytes).decode()
    prompt = """
    Extract invoice data and return ONLY valid JSON with this exact structure:
    {
      "vendor": "string",
      "invoice_number": "string",
      "date": "YYYY-MM-DD",
      "total": number,
      "currency": "string",
      "line_items": [
        {"description": "string", "qty": number, "unit_price": number, "amount": number}
      ]
    }
    If a field is not found, use null.
    """
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[
            types.Part.from_bytes(data=pdf_bytes, mime_type="application/pdf"),
            prompt
        ]
    )
    text = response.text.strip().removeprefix("```json").removesuffix("```").strip()
    return json.loads(text)
