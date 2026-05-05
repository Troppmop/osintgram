from dotenv import load_dotenv
import os

class Config:
    def __init__(self):
        load_dotenv()
        self.POSTGRES_URL = os.getenv("POSTGRES_URL")

