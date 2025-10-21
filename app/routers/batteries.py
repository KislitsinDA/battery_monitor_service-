
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from .. import crud, schemas
from ..deps import get_db

router = APIRouter(prefix="/batteries", tags=["batteries"])

@router.post("", response_model=schemas.BatteryOut, status_code=201)
def create_battery(data: schemas.BatteryCreate, db: Session = Depends(get_db)):
    return crud.create_battery(db, data)

@router.get("", response_model=list[schemas.BatteryOut])
def list_batteries(db: Session = Depends(get_db)):
    return crud.get_batteries(db)

@router.get("/{battery_id}", response_model=schemas.BatteryOut)
def get_battery(battery_id: UUID, db: Session = Depends(get_db)):
    bat = crud.get_battery(db, battery_id)
    if not bat:
        raise HTTPException(status_code=404, detail="Battery not found")
    return bat

@router.put("/{battery_id}", response_model=schemas.BatteryOut)
def update_battery(battery_id: UUID, data: schemas.BatteryUpdate, db: Session = Depends(get_db)):
    bat = crud.get_battery(db, battery_id)
    if not bat:
        raise HTTPException(status_code=404, detail="Battery not found")
    return crud.update_battery(db, bat, data)

@router.delete("/{battery_id}", status_code=204)
def delete_battery(battery_id: UUID, db: Session = Depends(get_db)):
    bat = crud.get_battery(db, battery_id)
    if not bat:
        raise HTTPException(status_code=404, detail="Battery not found")
    crud.delete_battery(db, bat)
    return
