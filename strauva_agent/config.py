from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")
    app_name: str = "STRAUVA AI Growth Agent"
    brand_name: str = "STRAUVA"
    brand_category: str = "beauty and hair care"
    brand_voice: str = "premium, trustworthy, warm, evidence-conscious"
    target_market: str = "India"
    graph_api_version: str = "v27.0"
    instagram_user_id: str = ""
    meta_access_token: str = ""
    openai_api_key: str = ""
    openai_model: str = "gpt-4.1-mini"
    gemini_api_key: str = ""
    gemini_model: str = "gemini-3.5-flash-lite"
    mcp_access_token: str = ""
    approval_required: bool = True


settings = Settings()
