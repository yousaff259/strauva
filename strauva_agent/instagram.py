import httpx
from .config import settings


class InstagramAPIError(RuntimeError):
    pass


def _ready():
    if not settings.instagram_user_id or not settings.meta_access_token:
        raise InstagramAPIError("Instagram is not connected. Configure INSTAGRAM_USER_ID and META_ACCESS_TOKEN in deployment secrets.")


def _request(method: str, path: str, **kwargs):
    _ready()
    url = f"https://graph.facebook.com/{settings.graph_api_version}/{path.lstrip('/')}"
    params = kwargs.pop("params", {})
    params["access_token"] = settings.meta_access_token
    try:
        response = httpx.request(method, url, params=params, timeout=45, **kwargs)
        data = response.json()
    except Exception as exc:
        raise InstagramAPIError(f"Could not reach Meta Graph API: {exc}") from exc
    if response.is_error or "error" in data:
        raise InstagramAPIError(str(data.get("error", data)))
    return data


def account_profile():
    return _request("GET", settings.instagram_user_id, params={"fields": "id,username,name,biography,followers_count,follows_count,media_count,profile_picture_url"})


def recent_media(limit: int = 10):
    return _request("GET", f"{settings.instagram_user_id}/media", params={"fields": "id,caption,media_type,media_product_type,permalink,timestamp,like_count,comments_count", "limit": max(1, min(limit, 50))})


def publish_image(image_url: str, caption: str, approved: bool):
    if settings.approval_required and not approved:
        return {"status": "approval_required", "message": "Review the image URL and caption, then call again with approved=true."}
    if not image_url.startswith("https://"):
        raise ValueError("image_url must be a publicly accessible HTTPS URL.")
    container = _request("POST", f"{settings.instagram_user_id}/media", data={"image_url": image_url, "caption": caption})
    published = _request("POST", f"{settings.instagram_user_id}/media_publish", data={"creation_id": container["id"]})
    return {"status": "published", "creation_id": container["id"], "media": published}


def publish_reel(video_url: str, caption: str, approved: bool):
    if settings.approval_required and not approved:
        return {"status": "approval_required", "message": "Review the video URL and caption, then call again with approved=true."}
    if not video_url.startswith("https://"):
        raise ValueError("video_url must be a publicly accessible HTTPS URL.")
    container = _request("POST", f"{settings.instagram_user_id}/media", data={"media_type": "REELS", "video_url": video_url, "caption": caption, "share_to_feed": "true"})
    return {"status": "container_created", "creation_id": container["id"], "message": "Check container status until FINISHED, then publish using publish_reel_container."}


def publish_reel_container(creation_id: str, approved: bool):
    if settings.approval_required and not approved:
        return {"status": "approval_required", "message": "Confirm approval by calling again with approved=true."}
    status = _request("GET", creation_id, params={"fields": "status_code,status"})
    if status.get("status_code") != "FINISHED":
        return {"status": "not_ready", "container_status": status}
    result = _request("POST", f"{settings.instagram_user_id}/media_publish", data={"creation_id": creation_id})
    return {"status": "published", "media": result}


def media_insights(media_id: str):
    return _request("GET", f"{media_id}/insights", params={"metric": "reach,likes,comments,saved,shares,views"})
