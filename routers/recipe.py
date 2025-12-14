from fastapi import APIRouter

router = APIRouter(
    prefix="/api/recipe",
    tags=["레시피"]
)

@router.get("/recommend")
async def recommend_recipes():
    """유통기한 가까운 재료 우선 사용하여 레시피 추천"""
    return {"message": "레시피 추천 API"}

@router.get("/")
async def get_recipes():
    """레시피 목록 조회"""
    return {"message": "레시피 목록 조회 API"}

@router.get("/{recipe_id}")
async def get_recipe(recipe_id: int):
    """특정 레시피 조회"""
    return {"message": f"레시피 {recipe_id} 조회 API"}

