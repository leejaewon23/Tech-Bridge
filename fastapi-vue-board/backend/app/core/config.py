from pydantic_settings import BaseSettings
                                                                                                
class Settings(BaseSettings):

    GEMINI_API_KEY: str = ""

    
    DATABASE_URL: str                                                                          
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    ADMIN_SECRET: str = "admin_secret_change_me"                                                                                                
    class Config:
        env_file = ".env"                                                                      
                
settings = Settings()
