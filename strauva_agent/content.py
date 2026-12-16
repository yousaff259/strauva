from google import genai

from .config import settings


def generate_content_brief(
    objective: str,
    audience: str = "people in Kerala worried about hair fall",
    product: str = "hair oil",
    format: str = "Reel",
    **extra,
) -> dict:
    if not settings.gemini_api_key:
        return {
            "status": "needs_api_key",
            "message": "Set GEMINI_API_KEY in your Railway Variables (or .env locally).",
            "inputs": {"objective": objective, "audience": audience},
        }

    prompt = f"""You are the content strategist for {settings.brand_name}, a {settings.brand_category} brand.
Brand voice: {settings.brand_voice}
Market: {settings.target_market}

Create an original {format} concept for {product}.
Objective: {objective}
Audience: {audience}

Return:
1. Concept (2 lines)
2. Hook for the first 2 seconds (in Malayalam)
3. Shot-by-shot plan with a Malayalam voiceover line for each shot (about 20-30 seconds total)
4. Caption in Malayalam, with a clear call to action
5. 8 relevant hashtags

Rules: never claim to cure any condition or promise guaranteed results.
Use only mild, evidence-conscious wording about hair care."""

    try:
        client = genai.Client(api_key=settings.gemini_api_key)
        response = client.models.generate_content(
            model=settings.gemini_model, contents=prompt
        )
        text = response.text
    except Exception as exc:
        # Show the REAL reason (wrong model name, quota, invalid key, ...)
        return {
            "status": "gemini_error",
            "model": settings.gemini_model,
            "error_type": type(exc).__name__,
            "code": getattr(exc, "code", None),
            "message": str(exc)[:600],
        }

    if not text:
        return {
            "status": "gemini_error",
            "model": settings.gemini_model,
            "message": "Gemini returned an empty answer (it may have been blocked by a safety filter).",
        }

    return {
        "status": "draft_created",
        "brand": settings.brand_name,
        "approval_required": settings.approval_required,
        "brief": text,
    }
