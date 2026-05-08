from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
from uuid import UUID
from database import get_db
from models import Issue
from schemas import IssueResponse, AuthorityUpdate

router = APIRouter()

@router.get("/{authority_name}/issues", response_model=List[IssueResponse])
async def get_authority_issues(authority_name: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Issue)
        .where(Issue.authority == authority_name)
        .order_by(Issue.priority.desc(), Issue.created_at.asc())
    )
    issues = result.scalars().all()
    return issues

@router.patch("/{authority_name}/issues/{issue_id}", response_model=IssueResponse)
async def update_issue_status(
    authority_name: str, 
    issue_id: UUID, 
    update_data: AuthorityUpdate,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Issue).where(Issue.id == issue_id, Issue.authority == authority_name))
    issue = result.scalars().first()
    
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found or not assigned to this authority")
        
    if update_data.status:
        issue.status = update_data.status
    if update_data.authority_response:
        issue.authority_response = update_data.authority_response
        
    await db.commit()
    await db.refresh(issue)
    
    return issue
