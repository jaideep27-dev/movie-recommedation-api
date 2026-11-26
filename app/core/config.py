from pydantic_settings import BaseSettings, SettingsConfigDict

base_config = SettingsConfigDict(
    env_file="./.env", env_ignore_empty=True, extra="ignore"
)


class LLMSettings(BaseSettings):
    GOOGLE_EMBEDDING_MODEL: str
    GOOGLE_API_KEY: str

    model_config = base_config


llm_settings = LLMSettings()
