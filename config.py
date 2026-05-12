import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URI = os.getenv("DATABASE_URI", "postgresql://user:pass@localhost:5432/dwh")
API_BASE_URL = os.getenv("API_BASE_URL", "https://fakestoreapi.com")