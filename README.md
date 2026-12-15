# STRAUVA AI Growth Agent

A Python MCP server for STRAUVA's Instagram content workflow. The first agent connects to STRAUVA's own Instagram professional account, reviews recent posts and available insights, identifies content opportunities, and generates a seven-day content calendar.

## Current milestone: Agent 1

The first agent provides:
- Instagram connection test (instagram_connection_test)
- Account profile and recent-post reads
- Available per-post insights
- Instagram-connected content research (run_instagram_content_research)
- Seven-day content calendar (generate_weekly_content_calendar)
- Original content brief generation

This first version analyses STRAUVA's own account data. It does not scrape competitor accounts or claim to measure all Instagram trends. External trend and competitor research will be added as a separate permitted data source later.

## Status and safeguards

This is source code, not a deployed connector and not a guarantee of viral growth. Instagram access depends on Meta app setup, account eligibility, granted permissions and any required App Review. Publishing requires explicit approval by default. Do not disable approval during initial testing.

## Run locally

1. Use Python 3.11+.
2. Create and activate a virtual environment.
3. Install dependencies: pip install -r requirements.txt.
4. Copy .env.example to .env and fill in credentials. Never commit .env.
5. Generate a long random MCP_ACCESS_TOKEN and set it in .env.
6. Run: python -m strauva_agent.server.
7. Local MCP endpoint: http://127.0.0.1:8000/mcp. Send Authorization: Bearer <MCP_ACCESS_TOKEN> with every request.

## Meta setup

Configure the Meta developer app for the STRAUVA Instagram professional account and complete the required authorization flow. The exact permissions and token flow depend on whether you use Instagram Login or Facebook Login. This starter currently uses the Facebook Login Graph API host (graph.facebook.com).

Set INSTAGRAM_USER_ID, META_ACCESS_TOKEN and GRAPH_API_VERSION as environment variables in your deployment. Never paste access tokens into GitHub, source files, screenshots or chat messages.

The account ID currently associated with STRAUVA is configured outside the source code. Confirm that the token belongs to the same professional account and has the required profile/media read permissions; insights may require additional permissions.

## AI provider

Set at least one of OPENAI_API_KEY or GEMINI_API_KEY. OpenAI is preferred when both are configured. Model API usage is billed separately by the provider.

## MCP tools

- brand_profile
- create_content_brief
- instagram_connection_test
- get_instagram_profile
- get_recent_instagram_posts
- get_instagram_post_insights
- run_instagram_content_research
- generate_weekly_content_calendar
- publish_instagram_image (approval required)
- create_instagram_reel_container (approval required)
- publish_ready_reel (approval required)

## Deploy

Deploy as a Docker web service on a host that supports HTTPS and runtime port configuration. The server reads the host-provided PORT environment variable and defaults to 8000 locally.

The MCP endpoint is protected by bearer-token authentication. Set a strong, unique MCP_ACCESS_TOKEN in the hosting provider's secret-variable panel before deployment. Every MCP client request must include the header Authorization: Bearer <MCP_ACCESS_TOKEN>. The server fails to start if the token is missing. Never put the token in source code, GitHub, screenshots or chat messages.

Set secrets in the host's environment-variable panel, not in GitHub.

## Safety and limitations

This project does not scrape private data, buy followers, auto-follow/like, mass-DM, bypass platform limits, or guarantee virality. Use official APIs and comply with Meta policies. Do not publish automatically until the read, research and approval workflows have been tested.

## Next milestones

1. Complete live Instagram read test using the connected professional account.
2. Verify insights permissions and available metrics.
3. Run the content research and weekly calendar end to end.
4. Test one publishing flow only after reviewing and explicitly approving a specific test post.
5. Add permitted external trend research, persistent history and scheduling.
