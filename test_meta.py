import os
import requests
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("META_ACCESS_TOKEN")
version = os.getenv("GRAPH_API_VERSION", "v27.0")
base = f"https://graph.facebook.com/{version}"

if not token:
    raise SystemExit("META_ACCESS_TOKEN is empty in .env")

needed = [
    "instagram_basic",
    "instagram_content_publish",
    "instagram_manage_insights",
    "pages_show_list",
    "pages_read_engagement",
]

# 1. Which permissions does this token have?
r = requests.get(f"{base}/debug_token",
                 params={"input_token": token, "access_token": token})
data = r.json()
if "error" in data:
    print("Token problem:", data["error"].get("message"))
    raise SystemExit()

info = data["data"]
print("Token valid:", info.get("is_valid"))
print("Expires:", "never" if info.get("expires_at") == 0 else info.get("expires_at"))
granted = info.get("scopes", [])
print("\nPermissions check:")
for p in needed:
    print(("  OK       " if p in granted else "  MISSING  ") + p)

# 2. Can it see an Instagram account?
r = requests.get(f"{base}/me/accounts",
                 params={"fields": "name,instagram_business_account",
                         "access_token": token})
pages = r.json().get("data", [])
print("\nFacebook Pages found:", len(pages))
for pg in pages:
    ig = pg.get("instagram_business_account", {}).get("id")
    print(" ", pg.get("name"), "-> Instagram ID:", ig)