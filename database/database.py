from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

# .env 파일에서 환경 변수 로드
load_dotenv()

# MONGODB_URL 환경 변수 읽기 (없으면 기본값 사용)
MONGO_URI = os.getenv("MONGODB_URL", "mongodb://localhost:27017")

client = AsyncIOMotorClient(MONGO_URI)
db = client["smart_chef"]