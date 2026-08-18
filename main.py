from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)
app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/productos/", response_model=schemas.ProductoResponse)
def create_producto(producto: schemas.ProductoCreate, db: Session = Depends(get_db)):
    return crud.create_producto(db, producto)

@app.get("/productos/", response_model=list[schemas.ProductoResponse])
def read_productos(db: Session = Depends(get_db)):
    return crud.get_productos(db)

@app.get("/productos/{producto_id}", response_model=schemas.ProductoResponse)
def read_producto(producto_id: int, db: Session = Depends(get_db)):
    res = crud.get_producto(db, producto_id)
    if not res: raise HTTPException(status_code=404, detail="Producto no encontrado")
    return res

@app.put("/productos/{producto_id}", response_model=schemas.ProductoResponse)
def update_producto(producto_id: int, producto: schemas.ProductoCreate, db: Session = Depends(get_db)):
    res = crud.update_producto(db, producto_id, producto)
    if not res: raise HTTPException(status_code=404, detail="Producto no encontrado")
    return res

@app.delete("/productos/{producto_id}")
def delete_producto(producto_id: int, db: Session = Depends(get_db)):
    res = crud.delete_producto(db, producto_id)
    if not res: raise HTTPException(status_code=404, detail="Producto no encontrado")
    return {"message": "Producto eliminado exitosamente"}