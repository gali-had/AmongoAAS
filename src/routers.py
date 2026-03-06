import datetime
import re
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from src.mongo_writer import write_to_mongo
from src.postgres_writer import write_deployment, get_deployment_by_id

router = APIRouter()


class DeploymentRequest(BaseModel):
    db_name: str
    username: str


class DeploymentResponse(BaseModel):
    id: int
    db_name: str
    status: str
    username: str
    creation_time: datetime


@router.post("/deployments")
def create_new_deployment(db_name, username):

    if not re.fullmatch(r"[A-Za-z]{3,}", username):
        raise HTTPException(status_code=400, detail="username must be at least 3 letters")

    prefix = f"{username}-"
    if not db_name.startswith(prefix):
        raise HTTPException(status_code=400, detail=f"db_name must start with '{prefix}'")

    db_id = write_to_mongo(db_name=db_name)

    deployment_id = write_deployment(db_name=db_name, status="created", username=username)

    return {"id": deployment_id}


@router.get("/deployments/{deployment_id}", response_model=DeploymentResponse)
def get_deployment(deployment_id: int):
    row = get_deployment_by_id(deployment_id)
    if row is None:
        raise HTTPException(status_code=404, detail="deployment not found")

    return {
        "id": row.id,
        "db_name": row.db_name,
        "status": row.status,
        "username": row.username,
        "creation_time": row.creation_time,
    }
