from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_hostname: str = 'localhost'
    database_port: str = '5432'
    database_password: str
    database_name: str = 'fastAPI'
    database_username: str = 'postgres'
    secret_key: str = '87987g987987987g98df7sg98sdgoyilwgufyds98g7jkgh8sd8'
    algorithm: str = 'HS256'
    access_token_expire_minutes: int = 60

    model_config = SettingsConfigDict(env_file='.env')


settings = Settings()
