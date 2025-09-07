from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_title: str = 'Благотворительный проект для кошачих'
    database_url: str
    secret: str = 'SECRET'

    class Config:
        env_file = '.env'


settings = Settings()