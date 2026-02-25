from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path


class Settings(BaseSettings):
    bot_token: 8646823051:AAFDxz7zJSifThYiKcLFGxoGMZ9oB2zuJSA
    admin_id: 7062072067
    channel_link: @aye

    card_number: 12345
    phone_sbp: 123
    crypto_wallet: s2929 9

    model_config = SettingsConfigDict(
        env_file=Path(__file__).parent.parent.parent / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
