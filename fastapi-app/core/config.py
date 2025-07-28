from pydantic import BaseModel
from pydantic import PostgresDsn
from pydantic_settings import BaseSettings


class Runconfig(BaseModel):
    host: str = "0.0.0.0"
    port: int = 8000


class APIPrefix(BaseSettings):
    prefix: str = "/api"


class DatabaseConfig(BaseModel):
    url: PostgresDsn
    echo: bool = False
    echo_pool: bool = False
    max_overflow: int = 50
    pool_size: int = 10


class Settings(BaseSettings):
    run: Runconfig = Runconfig()
    api: APIPrefix = APIPrefix()
    db: DatabaseConfig


settings = Settings()
