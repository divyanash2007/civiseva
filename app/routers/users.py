from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List, Optional
from database import get_db
from models import Issue
from schemas import IssueResponse
from services import categorize_issue
from cloudinary_service import upload_image

router = APIRouter()

@router.post("/", response_model=IssueResponse)
async def report_issue(
    user_id: str = Form(...),
    description: str = Form(...),
    latitude: Optional[float] = Form(None),
    longitude: Optional[float] = Form(None),
    image: Optional[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db)
):
    image_url = None
    if image:
        # Upload image to Cloudinary
        image_url = await upload_image(image)
        
    # Analyze with LLM
    llm_result = await categorize_issue(description)
    
    new_issue = Issue(
        user_id=user_id,
        description=description,
        image_path=image_url,
        latitude=latitude,
        longitude=longitude,
        authority=llm_result["authority"],
        priority=llm_result["priority"]
    )
    
    db.add(new_issue)
    await db.commit()
    await db.refresh(new_issue)
    
    return new_issue

@router.get("/user/{user_id}", response_model=List[IssueResponse])
async def get_user_issues(user_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Issue).where(Issue.user_id == user_id).order_by(Issue.created_at.desc()))
    issues = result.scalars().all()
    return issues
