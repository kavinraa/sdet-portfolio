import os

class Config:
    BASE_URL = os.getenv("API_BASE_URL" , "https://reqres.in/api")
    API_KEY =  os.getenv("REQRES_API_KEY" , "")
    TIMEOUT = int(os.getenv("API_TIMEOUT" , "10"))

    