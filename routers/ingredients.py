from fastapi import APIRouter, Request

router = APIRouter(
    prefix="/api/fridge/ingredients",
    tags=["냉장고 - 재료"]
)

@router.get("/")
async def get_ingredients():
    """재료 목록 조회"""
    return {"message": "재료 목록 조회 API"}

@router.post("/")
async def create_ingredient(request: Request):
    data = await request.json()
    print("받은 데이터:", data)
    return {"message": "재료 추가 API", "received": data}

@router.get("/{ingredient_id}")
async def get_ingredient(ingredient_id: int):
    """특정 재료 조회"""
    return {"message": f"재료 {ingredient_id} 조회 API"}

@router.put("/{ingredient_id}")
async def update_ingredient(ingredient_id: int):
    """재료 정보 수정"""
    return {"message": f"재료 {ingredient_id} 수정 API"}

@router.delete("/{ingredient_id}")
async def delete_ingredient(ingredient_id: int):    
    """재료 삭제"""
    return {"message": f"재료 {ingredient_id} 삭제 API"}

