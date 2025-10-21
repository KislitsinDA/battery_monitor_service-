
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from .. import crud, schemas, models
from ..deps import get_db

router = APIRouter(prefix="/links", tags=["links"])

@router.post("/devices/{device_id}/attach", status_code=201)
def attach_battery(device_id: UUID, link: schemas.LinkCreate, db: Session = Depends(get_db)):
    _, err = crud.link_battery_to_device(db, device_id=device_id, battery_id=link.battery_id)
    if err:
        raise HTTPException(status_code=400, detail=err)
    return {"status": "attached"}

@router.delete("/devices/{device_id}/detach/{battery_id}", status_code=204)
def detach_battery(device_id: UUID, battery_id: UUID, db: Session = Depends(get_db)):
    ok = crud.unlink_battery_from_device(db, device_id=device_id, battery_id=battery_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Link not found")
    return

@router.get("/devices/{device_id}/batteries", response_model=list[schemas.BatteryOut])
def list_batteries_for_device(device_id: UUID, db: Session = Depends(get_db)):
    dev = db.get(models.Device, device_id)
    if not dev:
        raise HTTPException(status_code=404, detail="Device not found")
    return dev.batteries

@router.get("/batteries/{battery_id}/devices", response_model=list[schemas.DeviceOut])
def list_devices_for_battery(battery_id: UUID, db: Session = Depends(get_db)):
    bat = db.get(models.Battery, battery_id)
    if not bat:
        raise HTTPException(status_code=404, detail="Battery not found")
    return bat.devices
