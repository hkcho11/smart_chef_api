from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class IngredientCreate(BaseModel):
    """재료 생성 요청 스키마"""
    name: str = Field(..., description="재료 이름")
    emoji: str = Field(..., description="재료 이모지")
    category: str = Field(..., description="재료 카테고리")
    quantity: str = Field(..., description="재료 수량")
    expiry_date: datetime = Field(..., description="재료 유통기한")
    storage: str = Field(..., description="재료 저장 방법")

class IngredientResponse(BaseModel):
    """재료 응답 스키마"""
    id: str = Field(..., description="재료 ID")
    name: str
    emoji: Optional[str] = None
    category: Optional[str] = None
    quantity: Optional[str] = None
    expiry_date: Optional[datetime] = None
    storage: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
