from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.schemas.item import ItemCreate, ItemResponse
from app.models.item import Item
from app.database import get_db

router = APIRouter(prefix="/items", tags=["Items"])

@router.post("/", response_model=ItemResponse)
def create_item(
    data: ItemCreate,
    db: Session = Depends(get_db)
):
    item = Item(**data.dict(), owner_id=1)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.get("/", response_model=list[ItemResponse])
def list_items(
    db: Session = Depends(get_db),
    search: str | None = None,
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1)
):
    query = db.query(Item)

    if search:
        query = query.filter(Item.title.contains(search))

    items = query.offset((page - 1) * limit).limit(limit).all()

    return items
