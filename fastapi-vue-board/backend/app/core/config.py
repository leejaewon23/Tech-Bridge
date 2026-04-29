from pydantic_settings import BaseSettings
                                                                                                
class Settings(BaseSettings):

    GEMINI_API_KEY: str = ""

    
    DATABASE_URL: str                                                                          
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    ADMIN_SECRET: str = "admin_secret_change_me"                                                                                                
    WORKNET_API_KEY: str = ""
    WORKNET_API_URL: str = "https://www.work24.go.kr/cm/openApi/call/wk/callOpenApiSvcInfo210L01.do"
    KIPRIS_API_KEY: str = ""
    KIPRIS_IDEA_API_URL: str = "http://plus.kipris.or.kr/openapi/rest/IdeaDBInfoService/ideaDBInfo"

    class Config:
        env_file = ".env"                                                                      
                
settings = Settings()
