from pydantic import BaseModel
from pydantic_settings import BaseSettings


class Runconfig(BaseModel):
    host: str = "0.0.0.0"
    port: int = 8000


class APIPrefix(BaseSettings):
    prefix: str = "/api"


class Settings(BaseSettings):
    run: Runconfig = Runconfig()
    api: APIPrefix = APIPrefix()


settings = Settings()
