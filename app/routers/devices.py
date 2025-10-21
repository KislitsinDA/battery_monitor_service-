from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from .. import crud, schemas
from ..deps import get_db

router = APIRouter(prefix="/devices", tags=["devices"])

@router.post("", response_model=schemas.DeviceOut, status_code=201)
def create_device(data: schemas.DeviceCreate, db: Session = Depends(get_db)):
    return crud.create_device(db, data)

@router.get("", response_model=list[schemas.DeviceOut])
def list_devices(db: Session = Depends(get_db)):
    return crud.get_devices(db)

@router.get("/{device_id}", response_model=schemas.DeviceOut)
def get_device(device_id: UUID, db: Session = Depends(get_db)):
    dev = crud.get_device(db, device_id)
    if not dev:
        raise HTTPException(status_code=404, detail="Device not found")
    return dev

@router.put("/{device_id}", response_model=schemas.DeviceOut)
def update_device(device_id: UUID, data: schemas.DeviceUpdate, db: Session = Depends(get_db)):
    dev = crud.get_device(db, device_id)
    if not dev:
        raise HTTPException(status_code=404, detail="Device not found")
    return crud.update_device(db, dev, data)

@router.delete("/{device_id}", status_code=204)
def delete_device(device_id: UUID, db: Session = Depends(get_db)):
    dev = crud.get_device(db, device_id)
    if not dev:
        raise HTTPException(status_code=404, detail="Device not found")
    crud.delete_device(db, dev)
    return
