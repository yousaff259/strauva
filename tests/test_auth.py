from strauva_agent.auth import BearerTokenAuthMiddleware


def test_bearer_token_auth_accepts_exact_token():
    middleware = BearerTokenAuthMiddleware(None, "test-secret")
    assert middleware.is_authorized([(b"authorization", b"Bearer test-secret")])


def test_bearer_token_auth_rejects_missing_or_wrong_token():
    middleware = BearerTokenAuthMiddleware(None, "test-secret")
    assert not middleware.is_authorized([])
    assert not middleware.is_authorized([(b"authorization", b"Bearer wrong-secret")])
    assert not middleware.is_authorized([(b"authorization", b"test-secret")])


def test_bearer_token_auth_requires_configured_secret():
    try:
        BearerTokenAuthMiddleware(None, "")
    except ValueError:
        return
    raise AssertionError("Expected missing MCP_ACCESS_TOKEN to fail closed")
