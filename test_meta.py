"""Manual Meta token diagnostic.

Run with: python test_meta.py
This file is intentionally safe to import during pytest collection.
"""
import os

import httpx
from dotenv import load_dotenv


def main() -> int:
    load_dotenv()
    token = os.getenv("META_ACCESS_TOKEN")
    version = os.getenv("GRAPH_API_VERSION", "v27.0")
    base = f"https://graph.facebook.com/{version}"

    if not token:
        print("META_ACCESS_TOKEN is empty in .env; skipping live Meta check.")
        return 0

    needed = [
        "instagram_basic",
        "instagram_content_publish",
        "instagram_manage_insights",
        "pages_show_list",
        "pages_read_engagement",
    ]

    # 1. Inspect permissions granted to this token.
    response = httpx.get(
        f"{base}/debug_token",
        params={"input_token": token, "access_token": token},
        timeout=30,
    )
    data = response.json()
    if "error" in data:
        print("Token problem:", data["error"].get("message"))
        return 1

    info = data["data"]
    print("Token valid:", info.get("is_valid"))
    print(
        "Expires:",
        "never" if info.get("expires_at") == 0 else info.get("expires_at"),
    )
    granted = info.get("scopes", [])
    print("\nPermissions check:")
    for permission in needed:
        status = "OK" if permission in granted else "MISSING"
        print(f"  {status:8} {permission}")

    # 2. Check whether the token can see a Page linked to Instagram.
    response = httpx.get(
        f"{base}/me/accounts",
        params={
            "fields": "name,instagram_business_account",
            "access_token": token,
        },
        timeout=30,
    )
    pages = response.json().get("data", [])
    print("\nFacebook Pages found:", len(pages))
    for page in pages:
        instagram_id = page.get("instagram_business_account", {}).get("id")
        print(" ", page.get("name"), "-> Instagram ID:", instagram_id)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
