from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str
    ENV: str

    QDRANT_HOST: str
    QDRANT_PORT: int
    COLLECTION_NAME: str

    EMBEDDING_MODEL: str

    CHUNK_SIZE: int
    CHUNK_OVERLAP: int

    VECTOR_DIMENSION: int

    TOP_K_RESULTS: int

    class Config:
        env_file = ".env"


settings = Settings()