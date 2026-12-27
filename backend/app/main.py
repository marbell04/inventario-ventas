from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from . import models, schemas
from .database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Inventario y Ventas")


@app.post("/productos", response_model=schemas.ProductoRespuesta, status_code=201)
def crear_producto(producto: schemas.ProductoCrear, db: Session = Depends(get_db)):
    nuevo = models.Producto(**producto.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo


@app.get("/productos", response_model=list[schemas.ProductoRespuesta])
def listar_productos(db: Session = Depends(get_db)):
    return db.query(models.Producto).all()