import json
from groq import AsyncGroq
from core.config import settings
import logging

logger = logging.getLogger(__name__)

# Initialize Groq client
# Ensure the API key is passed correctly, though it might default to the GROQ_API_KEY env var
client = None
if settings.GROQ_API_KEY:
    client = AsyncGroq(api_key=settings.GROQ_API_KEY)

async def categorize_issue(description: str) -> dict:
    """
    Uses the Groq LLM to determine the authority and priority based on the issue description.
    Expected output: JSON with "authority" (str) and "priority" (int 1-5).
    """
    if not client:
        logger.warning("Groq client not initialized. Falling back to default categorization.")
        return {"authority": "General", "priority": 3}

    system_prompt = """
    You are an intelligent civic issue categorization system. 
    Analyze the following user issue description and determine:
    1. The appropriate authority to handle it. Choose from EXACTLY ONE of the following: Water, Fire, Road, Garbage, Electricity. If none fit perfectly, pick the closest one or "General".
    2. The priority level of the issue on a scale of 1 to 5, where 1 is lowest and 5 is highest (e.g., immediate threat to life/property).

    Respond ONLY with a valid JSON object in the following format:
    {"authority": "Chosen Authority", "priority": 3}
    Do not include any markdown formatting, code blocks, or additional text. Just the raw JSON.
    """

    try:
        chat_completion = await client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": description}
            ],
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            temperature=0.0,
            max_tokens=100
        )
        response_text = chat_completion.choices[0].message.content.strip()
        
        # Sometimes models wrap response in ```json ... ```
        if response_text.startswith("```json"):
            response_text = response_text[7:-3].strip()
        elif response_text.startswith("```"):
            response_text = response_text[3:-3].strip()

        result = json.loads(response_text)
        return {
            "authority": result.get("authority", "General"),
            "priority": int(result.get("priority", 3))
        }
    except Exception as e:
        logger.error(f"Error during LLM categorization: {e}")
        return {"authority": "General", "priority": 3}
