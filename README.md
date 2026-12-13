# STRAUVA AI Growth Agent

A Python MCP server starter for a beauty-brand Instagram growth workflow. It provides brand context, AI-assisted content briefs, Instagram Business profile/media/insights reads, and approval-gated image/Reel publishing tools.

## Status

This is source code, not a deployed connector and not a guarantee of viral growth. Instagram access depends on Meta app setup, account eligibility, granted permissions and any required App Review. Publishing requires explicit approval by default.

## Run locally

1. Use Python 3.11+.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`.
4. Copy `.env.example` to `.env` and fill in credentials. Never commit `.env`.
5. Run: `python -m strauva_agent.server`.
6. Local MCP endpoint: `http://127.0.0.1:8000/mcp`.

## Meta setup

Create a Meta developer app, configure Instagram API access for your Business account, complete the required login/authorization flow, and obtain the Instagram professional account ID and access token. The exact permissions and token flow depend on whether you use Instagram Login or Facebook Login. This starter currently uses the Facebook Login Graph API host (`graph.facebook.com`).

Set `INSTAGRAM_USER_ID`, `META_ACCESS_TOKEN` and `GRAPH_API_VERSION` as environment variables in your deployment. Do not paste credentials into source code or GitHub.

## MCP tools

- `brand_profile`
- `create_content_brief`
- `get_instagram_profile`
- `get_recent_instagram_posts`
- `get_instagram_post_insights`
- `publish_instagram_image` (approval required)
- `create_instagram_reel_container` (approval required)
- `publish_ready_reel` (approval required)

## Deploy

Deploy as a Docker web service on a host that supports persistent HTTPS services. Set the start command to `python -m strauva_agent.server`, expose port 8000, and configure secrets in the host's environment-variable panel. Use the deployed HTTPS `/mcp` endpoint in MCP-compatible clients. Before public exposure, configure transport-level authentication (OAuth or a host-supported access gateway). Do not expose an unauthenticated credential-bearing MCP server to the internet.

## Safety and limitations

This project does not scrape private data, buy followers, auto-follow/like, mass-DM, bypass platform limits, or guarantee virality. Use official APIs and comply with Meta policies. Keep publishing approval enabled until tested.

## Next milestones

1. Add secure OAuth/token refresh and multi-account support.
2. Add a permitted trend-research provider with source URLs and timestamps.
3. Persist experiments and post metrics in a database.
4. Add a content calendar, approval queue and scheduled publishing.
5. Add compliant comment/message workflows after permission and safety checks.
