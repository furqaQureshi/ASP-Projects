from openai import OpenAI
from .config import get_openai_api_key, get_openai_base_url

def qualify_lead(business_name, description, niche):
    """
    Uses LLM to determine if a business is a good lead for the given niche.
    Returns a score and a brief reasoning.
    """
    api_key = get_openai_api_key()
    base_url = get_openai_base_url()

    if not api_key:
        return {"score": "N/A", "reason": "API Key not set."}

    client = OpenAI(api_key=api_key, base_url=base_url)

    prompt = f"""
    You are a professional lead generation assistant.
    Given a business name, its description, and a target niche, determine if this business is a highly relevant lead.

    Niche: {niche}
    Business Name: {business_name}
    Description: {description}

    Provide your response in the following format:
    Score: [0-10, where 10 is perfectly relevant]
    Reason: [1-2 sentences explaining why]
    """

    # For OpenRouter or OpenAI
    model = "openai/gpt-4o" if "openrouter" in base_url else "gpt-4o"

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a lead generation expert."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=150
        )

        content = response.choices[0].message.content.strip()

        # Robust parsing using keywords
        score = "N/A"
        reason = "N/A"

        content_lines = content.split('\n')
        for line in content_lines:
            clean_line = line.replace('*', '').strip()
            if clean_line.lower().startswith("score:"):
                score = clean_line.split(":", 1)[1].strip()
            elif clean_line.lower().startswith("reason:"):
                reason = clean_line.split(":", 1)[1].strip()

        return {"score": score, "reason": reason}
    except Exception as e:
        return {"score": "Error", "reason": str(e)}
