import hmac


class BearerTokenAuthMiddleware:
    """Require a fixed bearer token for every HTTP request to the MCP app."""

    def __init__(self, app, token: str):
        if not token or not token.strip():
            raise ValueError("MCP_ACCESS_TOKEN must be configured before starting the server.")
        self.app = app
        self.expected = ("Bearer " + token.strip()).encode("utf-8")

    def is_authorized(self, headers) -> bool:
        supplied = dict(headers).get(b"authorization", b"")
        return hmac.compare_digest(supplied, self.expected)

    async def __call__(self, scope, receive, send):
        if scope.get("type") != "http":
            await self.app(scope, receive, send)
            return

        if not self.is_authorized(scope.get("headers", [])):
            body = b'{"error":"unauthorized","message":"A valid bearer token is required."}'
            await send({
                "type": "http.response.start",
                "status": 401,
                "headers": [
                    (b"content-type", b"application/json"),
                    (b"content-length", str(len(body)).encode("ascii")),
                    (b"www-authenticate", b"Bearer"),
                ],
            })
            await send({"type": "http.response.body", "body": body})
            return

        await self.app(scope, receive, send)
