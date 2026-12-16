from mcp.server.fastmcp import FastMCP
from .config import settings
from .content import generate_content_brief
from .instagram import account_profile, recent_media, publish_image, publish_reel, publish_reel_container, media_insights

mcp = FastMCP(settings.app_name, stateless_http=True, json_response=True, host="0.0.0.0", port=8000)


@mcp.tool()
def brand_profile() -> dict:
    """Return the configured STRAUVA brand brief and operating safeguards."""
    return {"name": settings.brand_name, "category": settings.brand_category, "voice": settings.brand_voice, "market": settings.target_market, "approval_required": settings.approval_required}


@mcp.tool()
def create_content_brief(objective: str, audience: str, format: str = "Reel", product: str = "STRAUVA hair oil") -> dict:
    """Generate an original content concept, script, caption and test hypothesis."""
    return return generate_content_brief(objective, audience, product=product, format=format)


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
def publish_instagram_image(image_url: str, caption: str, approved: bool = False) -> dict:
    """Publish a public HTTPS image URL. Requires explicit approved=true confirmation."""
    return publish_image(image_url, caption, approved)


@mcp.tool()
def create_instagram_reel_container(video_url: str, caption: str, approved: bool = False) -> dict:
    """Create a Reel upload container from a public HTTPS video URL; approval required."""
    return publish_reel(video_url, caption, approved)


@mcp.tool()
def publish_ready_reel(creation_id: str, approved: bool = False) -> dict:
    """Publish a previously created Reel container after Meta reports it is FINISHED; approval required."""
    return publish_reel_container(creation_id, approved)


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
