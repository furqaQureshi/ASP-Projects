from openai import OpenAI
from .config import get_openai_api_key

def qualify_lead(business_name, description, niche):
    """
    Uses OpenAI to determine if a business is a good lead for the given niche.
    Returns a score and a brief reasoning.
    """
    api_key = get_openai_api_key()
    if not api_key:
        return {"score": "N/A", "reason": "OpenAI API Key not set."}

    client = OpenAI(api_key=api_key)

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

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a lead generation expert."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=150
        )

        content = response.choices[0].message.content.strip()

        # Simple parsing
        lines = content.split('\n')
        score = "N/A"
        reason = "N/A"
        for line in lines:
            if line.lower().startswith("score:"):
                score = line.split(":", 1)[1].strip()
            elif line.lower().startswith("reason:"):
                reason = line.split(":", 1)[1].strip()

        return {"score": score, "reason": reason}
    except Exception as e:
        return {"score": "Error", "reason": str(e)}
