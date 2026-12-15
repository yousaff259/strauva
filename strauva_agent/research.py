"""Instagram-connected content research for STRAUVA.

This first agent analyses only data available from STRAUVA's own connected
professional Instagram account. It does not scrape competitor accounts.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any

from .config import settings
from .instagram import account_profile, recent_media, media_insights


def _collect_instagram_snapshot(post_limit: int = 12) -> dict[str, Any]:
    """Read the connected account, recent media and available post insights."""
    profile = account_profile()
    media_response = recent_media(post_limit)
    posts = media_response.get("data", [])
    enriched_posts: list[dict[str, Any]] = []

    for post in posts:
        item = dict(post)
        media_id = post.get("id")
        if media_id:
            try:
                item["insights"] = media_insights(media_id)
            except Exception as exc:  # Insights permissions/metrics can vary.
                item["insights_unavailable"] = str(exc)
        enriched_posts.append(item)

    return {
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "profile": profile,
        "recent_posts": enriched_posts,
        "post_count_returned": len(enriched_posts),
    }


def _ask_model(prompt: str) -> dict[str, Any]:
    """Use OpenAI when configured; otherwise use Gemini."""
    raw_text = ""
    if settings.openai_api_key:
        from openai import OpenAI

        client = OpenAI(api_key=settings.openai_api_key)
        response = client.chat.completions.create(
            model=settings.openai_model,
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are STRAUVA's evidence-conscious Instagram content "
                        "research strategist. Return valid JSON only. Never invent "
                        "Instagram metrics, customer testimonials, product ingredients, "
                        "or medical/scientific claims."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0.7,
        )
        raw_text = response.choices[0].message.content or "{}"
    elif settings.gemini_api_key:
        from google import genai

        client = genai.Client(api_key=settings.gemini_api_key)
        response = client.models.generate_content(
            model=settings.gemini_model,
            contents=prompt + "\nReturn valid JSON only. Do not use markdown fences.",
        )
        raw_text = response.text or "{}"
    else:
        return {
            "status": "needs_api_key",
            "message": "Set OPENAI_API_KEY or GEMINI_API_KEY in the hosting environment.",
        }

    try:
        parsed = json.loads(raw_text)
    except json.JSONDecodeError:
        return {"status": "invalid_model_json", "raw_output": raw_text}
    return {"status": "success", "result": parsed}


def test_instagram_connection() -> dict[str, Any]:
    """Verify live read access to STRAUVA's Instagram professional account."""
    snapshot = _collect_instagram_snapshot(post_limit=5)
    profile = snapshot["profile"]
    return {
        "status": "connected",
        "username": profile.get("username"),
        "instagram_user_id": profile.get("id"),
        "followers_count": profile.get("followers_count"),
        "media_count": profile.get("media_count"),
        "recent_posts_returned": snapshot["post_count_returned"],
        "retrieved_at": snapshot["retrieved_at"],
    }


def run_content_research(post_limit: int = 12) -> dict[str, Any]:
    """Analyse STRAUVA's own Instagram performance and produce content opportunities."""
    snapshot = _collect_instagram_snapshot(post_limit=post_limit)
    prompt = f"""
Create a practical Instagram content research report for STRAUVA, a premium,
trustworthy hair-care brand targeting India, initially Kerala.

Brand voice: {settings.brand_voice}
Product context: STRAUVA hair oil. Do not invent ingredients or product claims.
Brand category: {settings.brand_category}
Target market: {settings.target_market}

Use the connected account data below. Separate measured facts from hypotheses.
If there are few posts or missing insights, say so and do not pretend the sample
is statistically reliable. Do not claim that own-account data represents all
Instagram trends or competitor performance.

ACCOUNT DATA:
{json.dumps(snapshot, ensure_ascii=False)}

Return JSON with these keys:
- account_observations: array of concise observations supported by the data
- data_limitations: array
- audience_content_opportunities: array of 5-8 ideas, each with audience problem,
  hook, format, pillar (education/emotional/product/trust/sales), rationale,
  suggested CTA, and evidence_or_hypothesis
- winning_patterns_to_test: array of testable hypotheses, not asserted facts
- recommended_content_mix: object with percentage allocations totalling 100
- next_research_actions: array

Prioritise helpful education, emotionally resonant stories, product transparency,
and ethical sales. Avoid guaranteed hair-growth claims or claims to treat disease.
"""
    result = _ask_model(prompt)
    if result["status"] != "success":
        return result
    return {
        "status": "research_complete",
        "brand": settings.brand_name,
        "source": "STRAUVA's connected Instagram professional account",
        "retrieved_at": snapshot["retrieved_at"],
        "instagram_snapshot": {
            "username": snapshot["profile"].get("username"),
            "followers_count": snapshot["profile"].get("followers_count"),
            "posts_analysed": snapshot["post_count_returned"],
        },
        "research": result["result"],
    }


def generate_weekly_calendar(research_report: dict[str, Any] | None = None) -> dict[str, Any]:
    """Create a seven-day calendar based on the latest research report."""
    if research_report is None:
        research_report = run_content_research()
    if research_report.get("status") != "research_complete":
        return research_report

    prompt = f"""
Create a realistic 7-day Instagram content calendar for STRAUVA using this
research report:
{json.dumps(research_report, ensure_ascii=False)}

Brand voice: {settings.brand_voice}
Audience: Indian hair-care consumers, with Kerala as an initial market.
Create a balanced plan, not seven hard-sell advertisements. Include Reels,
carousels and Stories where appropriate. Do not invent product ingredients,
clinical proof, customer testimonials, discounts or results.

Return valid JSON with:
- week_objective
- calendar: exactly 7 objects, one per day, each containing day,
  publish_format, content_pillar, topic, opening_hook, creative_direction,
  caption_angle, CTA, production_checklist, approval_required
- weekly_success_metrics: array
- notes: array

Make every idea actionable and specific. Set approval_required to true for every
post. For Stories, use a simple poll/question or repurpose the day's topic.
"""
    result = _ask_model(prompt)
    if result["status"] != "success":
        return result
    return {
        "status": "calendar_created",
        "brand": settings.brand_name,
        "approval_required": True,
        "calendar": result["result"],
    }
