# 코드 10.3 config.py

--생략--
class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )

    database_username: str
    database_password: str
    jwt_secret: str
    email_password: str

--생략--