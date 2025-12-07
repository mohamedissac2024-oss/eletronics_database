from sqlalchemy.orm import Session
from . import models, schemas

def get_electronic(db: Session, electronic_id: int):
    return db.query(models.Electronic).filter(models.Electronic.id == electronic_id).first()

def get_electronics(db: Session, skip: int = 0, limit: int = 100, category: str | None = None):
    q = db.query(models.Electronic)
    if category:
        q = q.filter(models.Electronic.category == category)
    return q.offset(skip).limit(limit).all()

def create_electronic(db: Session, electronic: schemas.ElectronicCreate):
    db_item = models.Electronic(**electronic.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def update_electronic(db: Session, electronic_id: int, updates: schemas.ElectronicUpdate):
    item = get_electronic(db, electronic_id)
    if not item:
        return None
    for key, value in updates.dict(exclude_unset=True).items():
        setattr(item, key, value)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def delete_electronic(db: Session, electronic_id: int):
    item = get_electronic(db, electronic_id)
    if not item:
        return False
    db.delete(item)
    db.commit()
    return True
