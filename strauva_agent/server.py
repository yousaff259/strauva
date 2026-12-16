import os

import uvicorn
from mcp.server.fastmcp import FastMCP

from .auth import BearerTokenAuthMiddleware
from .config import settings
from .content import generate_content_brief
from .instagram import (
    account_profile,
    recent_media,
    publish_image,
    publish_reel,
    publish_reel_container,
    media_insights,
)
from .research import (
    test_instagram_connection,
    run_content_research,
    generate_weekly_calendar,
)

# Cloud platforms inject PORT at runtime; local development defaults to 8000.
mcp = FastMCP(
    settings.app_name,
    stateless_http=True,
    json_response=True,
    host="0.0.0.0",
    port=int(os.getenv("PORT", "8000")),
)


@mcp.tool()
def brand_profile() -> dict:
    """Return the configured STRAUVA brand brief and operating safeguards."""
    return {
        "name": settings.brand_name,
        "category": settings.brand_category,
        "voice": settings.brand_voice,
        "market": settings.target_market,
        "approval_required": settings.approval_required,
    }


@mcp.tool()
def create_content_brief(
    objective: str,
    audience: str,
    format: str = "Reel",
    product: str = "STRAUVA hair oil",
) -> dict:
    """Generate an original content concept, script, caption and test hypothesis."""
    return generate_content_brief(
        objective=objective,
        audience=audience,
        format=format,
        product=product,
    )


@mcp.tool()
def instagram_connection_test() -> dict:
    """Test live read access to the connected STRAUVA Instagram professional account."""
    return test_instagram_connection()


@mcp.tool()
def get_instagram_profile() -> dict:
    """Read the connected Instagram Business profile and account-level metrics."""
    return account_profile()


@mcp.tool()
def get_recent_instagram_posts(limit: int = 10) -> dict:
    """List recent media from the connected Instagram Business account."""
    return recent_media(limit)


@mcp.tool()
def get_instagram_post_insights(media_id: str) -> dict:
    """Retrieve available insights for a media item owned by the connected account."""
    return media_insights(media_id)


@mcp.tool()
def run_instagram_content_research(post_limit: int = 12) -> dict:
    """Analyse STRAUVA's own Instagram posts and insights to find content opportunities."""
    return run_content_research(post_limit=post_limit)


@mcp.tool()
def generate_weekly_content_calendar() -> dict:
    """Research the connected account and generate a seven-day STRAUVA content calendar."""
    return generate_weekly_calendar()


@mcp.tool()
def publish_instagram_image(
    image_url: str,
    caption: str,
    approved: bool = False,
) -> dict:
    """Publish a public HTTPS image URL. Requires explicit approved=true confirmation."""
    return publish_image(image_url, caption, approved)


@mcp.tool()
def create_instagram_reel_container(
    video_url: str,
    caption: str,
    approved: bool = False,
) -> dict:
    """Create a Reel upload container from a public HTTPS video URL; approval required."""
    return publish_reel(video_url, caption, approved)


@mcp.tool()
def publish_ready_reel(creation_id: str, approved: bool = False) -> dict:
    """Publish a previously created Reel container after Meta reports it is FINISHED."""
    return publish_reel_container(creation_id, approved)


if __name__ == "__main__":
    # Fail closed: never start a publicly reachable MCP server without authentication.
    app = BearerTokenAuthMiddleware(mcp.streamable_http_app(), settings.mcp_access_token)
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
