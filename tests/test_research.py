from strauva_agent import research


def test_instagram_connection_returns_profile_summary(monkeypatch):
    monkeypatch.setattr(
        research,
        "_collect_instagram_snapshot",
        lambda post_limit=5: {
            "profile": {
                "id": "123",
                "username": "strauva_",
                "followers_count": 42,
                "media_count": 8,
            },
            "post_count_returned": 3,
            "retrieved_at": "2026-12-15T00:00:00+00:00",
            "recent_posts": [],
        },
    )

    result = research.test_instagram_connection()

    assert result["status"] == "connected"
    assert result["username"] == "strauva_"
    assert result["recent_posts_returned"] == 3


def test_content_research_uses_instagram_snapshot(monkeypatch):
    snapshot = {
        "retrieved_at": "2026-12-15T00:00:00+00:00",
        "profile": {"username": "strauva_", "followers_count": 42},
        "recent_posts": [{"id": "post-1", "caption": "Hair care routine"}],
        "post_count_returned": 1,
    }
    monkeypatch.setattr(research, "_collect_instagram_snapshot", lambda post_limit=12: snapshot)
    monkeypatch.setattr(
        research,
        "_ask_model",
        lambda prompt: {
            "status": "success",
            "result": {
                "account_observations": ["One post was available for analysis."],
                "data_limitations": ["Small sample size."],
                "audience_content_opportunities": [],
                "winning_patterns_to_test": [],
                "recommended_content_mix": {},
                "next_research_actions": [],
            },
        },
    )

    result = research.run_content_research()

    assert result["status"] == "research_complete"
    assert result["instagram_snapshot"]["username"] == "strauva_"
    assert result["instagram_snapshot"]["posts_analysed"] == 1


def test_calendar_requires_research_success(monkeypatch):
    monkeypatch.setattr(
        research,
        "run_content_research",
        lambda: {"status": "needs_api_key", "message": "Set an AI key."},
    )

    result = research.generate_weekly_calendar()

    assert result["status"] == "needs_api_key"
