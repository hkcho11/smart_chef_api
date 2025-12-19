from fastapi import FastAPI, Depends, HTTPException, status
import uvicorn
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import List
from bson import ObjectId
from bson.errors import InvalidId
import os
from dotenv import load_dotenv
from routers import recipe, ingredients
from database.database import db
from schemas.ingredients import IngredientCreate, IngredientResponse
from fastapi.middleware.cors import CORSMiddleware

<<<<<<< HEAD

origins = [
    "http://localhost:3000", #리액트에서 받는 주소
    "http://127.0.0.1:3000",
]
=======
# .env 파일에서 환경 변수 로드
load_dotenv()

# CORS origins 환경 변수 읽기 (쉼표로 구분된 주소들)
CORS_ORIGINS = os.getenv(
    "CORS_ORIGINS"
).split(",")

# 공백 제거
origins = [origin.strip() for origin in CORS_ORIGINS]
>>>>>>> c76d37282cd252477e9b48b65184500d7da15a5c
# FastAPI 앱 생성
app = FastAPI(
    title="Smart Chef API",
    description="스마트 셰프 API - 재료 관리 및 레시피 추천 서비스",
    version="1.0.0"
)

def get_database() -> AsyncIOMotorDatabase:
    """데이터베이스 인스턴스 반환"""
    return db

# 라우터 등록
# /api/recipe로 시작하는 요청
app.include_router(recipe.router)

# /api/fridge로 시작하는 요청
app.include_router(ingredients.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,    
    allow_credentials=True,
    allow_methods=["*"],       
    allow_headers=["*"],      
)

# 루트 엔드포인트
@app.get("/")
async def root():
    return {
        "message": "Smart Chef API",
        "docs": "/docs"
    }

# Health Check 및 DB 연결 확인
@app.get("/health", tags=["Health"])
async def health_check(database: AsyncIOMotorDatabase = Depends(get_database)):
    """서버 및 데이터베이스 연결 상태 확인"""
    try:
        # MongoDB 연결 테스트
        await database.client.admin.command('ping')
        
        # 데이터베이스 이름 확인
        db_name = database.name
        
        # 컬렉션 목록 확인
        collections = await database.list_collection_names()
        
        return {
            "status": "healthy",
            "database": {
                "name": db_name,
                "connected": True,
                "collections": collections
            },
            "message": "서버와 데이터베이스가 정상적으로 연결되어 있습니다."
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": {
                "connected": False,
                "error": str(e)
            },
            "message": "데이터베이스 연결에 문제가 있습니다."
        }

@app.get("/ingredients", response_model=List[IngredientResponse], tags=["Ingredients"])
async def get_ingredients(database: AsyncIOMotorDatabase = Depends(get_database)):
    """모든 재료 조회"""
    try:
        collection = database["ingredients"]
        cursor = collection.find({})
        ingredients = await cursor.to_list(length=100)

        result = []
        for ingredient in ingredients:
            # 안전하게 필드 접근 (필드가 없거나 None일 수 있음)
            try:
                result.append(IngredientResponse(
                    id=str(ingredient.get("_id", "")),
                    name=ingredient.get("name", ""),
                    emoji=ingredient.get("emoji"),
                    category=ingredient.get("category"),
                    quantity=ingredient.get("quantity"),
                    expiry_date=ingredient.get("expiry_date"),
                    storage=ingredient.get("storage"),
                    created_at=ingredient.get("created_at"),
                    updated_at=ingredient.get("updated_at")
                ))
            except Exception as e:
                # 필드 타입이 맞지 않거나 필수 필드가 없는 경우 스킵
                print(f"재료 파싱 오류: {e}, 데이터: {ingredient}")
                continue
        
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"재료 조회 중 오류 발생: {str(e)}"
        )

@app.post("/ingredients", response_model=IngredientResponse, status_code=status.HTTP_201_CREATED, tags=["Ingredients"])
async def create_ingredient(
    ingredient: IngredientCreate,
    database: AsyncIOMotorDatabase = Depends(get_database)
):
    """새 재료 추가"""
    from datetime import datetime
    
    collection = database["ingredients"]
    
    # 재료 데이터 준비
    ingredient_data = ingredient.model_dump(exclude_none=True)
    ingredient_data["created_at"] = datetime.utcnow()
    ingredient_data["updated_at"] = datetime.utcnow()
    
    # 데이터베이스에 삽입
    result = await collection.insert_one(ingredient_data)
    
    # 삽입된 문서 조회
    inserted_ingredient = await collection.find_one({"_id": result.inserted_id})
    
    if not inserted_ingredient:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="재료 생성 후 조회 실패"
        )
    
    # 응답 형식으로 변환
    return {
        "id": str(inserted_ingredient["_id"]),
        "name": inserted_ingredient.get("name", ""),
        "emoji": inserted_ingredient.get("emoji"),
        "category": inserted_ingredient.get("category"),
        "quantity": inserted_ingredient.get("quantity"),
        "expiry_date": inserted_ingredient.get("expiry_date"),
        "storage": inserted_ingredient.get("storage"),
        "created_at": inserted_ingredient.get("created_at"),
        "updated_at": inserted_ingredient.get("updated_at")
    }


@app.delete("/ingredients/{ingredient_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Ingredients"])
async def delete_ingredient(
    ingredient_id: str,
    database: AsyncIOMotorDatabase = Depends(get_database)
):
    """재료 삭제"""
    try:
        # ObjectId 유효성 검사
        try:
            object_id = ObjectId(ingredient_id)
        except InvalidId:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"유효하지 않은 재료 ID 형식입니다: {ingredient_id}"
            )
        
        collection = database["ingredients"]
        
        # 재료 존재 여부 확인
        ingredient = await collection.find_one({"_id": object_id})
        if not ingredient:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"재료 ID {ingredient_id}를 찾을 수 없습니다."
            )
        
        # 재료 삭제
        result = await collection.delete_one({"_id": object_id})
        
        if result.deleted_count == 0:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="재료 삭제에 실패했습니다."
            )
        
        # 204 No Content 응답 (본문 없음)
        return None
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"재료 삭제 중 오류 발생: {str(e)}"
        )

# 서버 실행
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)