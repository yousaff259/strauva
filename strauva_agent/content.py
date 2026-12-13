from openai import OpenAI
from .config import settings


def generate_content_brief(objective: str, audience: str, format: str = "Reel", product: str = "STRAUVA hair oil"):
    if not settings.openai_api_key:
        return {
            "status": "needs_api_key",
            "message": "Set OPENAI_API_KEY in the deployment environment to enable AI content generation.",
            "inputs": {"objective": objective, "audience": audience, "format": format, "product": product},
        }
    client = OpenAI(api_key=settings.openai_api_key)
    prompt = f"""You are the content strategist for {settings.brand_name}, a {settings.brand_category} brand in {settings.target_market}. Brand voice: {settings.brand_voice}.
Create an original {format} concept for {product}. Objective: {objective}. Audience: {audience}.
Return a concept, first-2-second hook, shot-by-shot plan, on-screen text, voiceover, caption, CTA, 5-8 relevant hashtags, production notes, and one measurable hypothesis. Avoid guaranteed medical/cosmetic claims, fake testimonials, engagement bait, and copying competitors. Flag claims that need substantiation."""
    response = client.responses.create(model=settings.openai_model, input=prompt)
    return {"status": "draft_created", "brand": settings.brand_name, "content": response.output_text}
