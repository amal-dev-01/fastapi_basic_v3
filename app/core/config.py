from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: str = "ccce619e7ec20fabf543fb35a454a141f6723b872f149e3085b7c9fd0b13e689"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 360

    class Config:
        env_file = ".env"

settings = Settings()
