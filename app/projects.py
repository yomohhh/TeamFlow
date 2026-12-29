from fastapi import APIRouter, status
from app.db import SessionLocal
from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectRead
from sqlalchemy import select

router = APIRouter()

@router.get("/projects", response_model=list[ProjectRead])
def get_projects():
    with SessionLocal() as db:
        return db.scalars(select(Project)).all()

@router.post('/projects', response_model=ProjectRead,status_code=status.HTTP_201_CREATED)
def create_project(data: ProjectCreate):
    with SessionLocal() as db:
        project = Project(name=data.name, description=data.description)

        db.add(project)
        db.commit()
        db.refresh(project)

        return project