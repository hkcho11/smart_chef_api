from fastapi import FastAPI, Depends, HTTPException, status
import uvicorn
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import List
from routers import recipe, ingredients
from database.database import db
from schemas.ingredients import IngredientCreate, IngredientResponse
from fastapi.middleware.cors import CORSMiddleware


origins = [
    "http://localhost:3000", #리액트에서 받는 주소
    "http://127.0.0.1:3000",
]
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

# 서버 실행
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)