from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List

from . import models, schemas, crud
from .database import engine, Base, get_db

# create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Electronics Inventory API")

@app.get("/", tags=["root"])
def read_root():
    return {"message": "Electronics Inventory API — visit /docs for interactive API"}

@app.post("/items/", response_model=schemas.ElectronicOut, tags=["items"])
def create_item(item: schemas.ElectronicCreate, db: Session = Depends(get_db)):
    return crud.create_electronic(db, item)

@app.get("/items/", response_model=List[schemas.ElectronicOut], tags=["items"])
def list_items(skip: int = 0, limit: int = 100, category: str | None = Query(None), db: Session = Depends(get_db)):
    return crud.get_electronics(db, skip=skip, limit=limit, category=category)

@app.get("/items/{item_id}", response_model=schemas.ElectronicOut, tags=["items"])
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = crud.get_electronic(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@app.put("/items/{item_id}", response_model=schemas.ElectronicOut, tags=["items"])
def update_item(item_id: int, updates: schemas.ElectronicUpdate, db: Session = Depends(get_db)):
    updated = crud.update_electronic(db, item_id, updates)
    if not updated:
        raise HTTPException(status_code=404, detail="Item not found")
    return updated

@app.delete("/items/{item_id}", tags=["items"])
def delete_item(item_id: int, db: Session = Depends(get_db)):
    ok = crud.delete_electronic(db, item_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"deleted": item_id}
