
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from uuid import UUID
from . import models, schemas

# Device
def create_device(db: Session, data: schemas.DeviceCreate) -> models.Device:
    dev = models.Device(**data.model_dump())
    db.add(dev)
    db.commit()
    db.refresh(dev)
    return dev

def get_devices(db: Session):
    return db.execute(select(models.Device)).scalars().all()

def get_device(db: Session, id: UUID):
    return db.get(models.Device, id)

def update_device(db: Session, dev: models.Device, data: schemas.DeviceUpdate):
    for k, v in data.model_dump(exclude_none=True).items():
        setattr(dev, k, v)
    db.commit()
    db.refresh(dev)
    return dev

def delete_device(db: Session, dev: models.Device):
    db.delete(dev)
    db.commit()

# Battery
def create_battery(db: Session, data: schemas.BatteryCreate) -> models.Battery:
    bat = models.Battery(**data.model_dump())
    db.add(bat)
    db.commit()
    db.refresh(bat)
    return bat

def get_batteries(db: Session):
    return db.execute(select(models.Battery)).scalars().all()

def get_battery(db: Session, id: UUID):
    return db.get(models.Battery, id)

def update_battery(db: Session, bat: models.Battery, data: schemas.BatteryUpdate):
    for k, v in data.model_dump(exclude_none=True).items():
        setattr(bat, k, v)
    db.commit()
    db.refresh(bat)
    return bat

def delete_battery(db: Session, bat: models.Battery):
    db.delete(bat)
    db.commit()

# Linking
def link_battery_to_device(db: Session, device_id: UUID, battery_id: UUID, max_batteries_per_device: int = 5):
    device = db.get(models.Device, device_id)
    battery = db.get(models.Battery, battery_id)
    if device is None or battery is None:
        return None, "Device or Battery not found"
    # Check current count
    count = db.query(func.count(models.DeviceBattery.battery_id)).filter(models.DeviceBattery.device_id == device_id).scalar()
    if count >= max_batteries_per_device:
        return None, f"Device already has {count} batteries (limit {max_batteries_per_device})"
    # Check existing link
    existing = db.query(models.DeviceBattery).filter_by(device_id=device_id, battery_id=battery_id).first()
    if existing:
        return existing, None
    link = models.DeviceBattery(device_id=device_id, battery_id=battery_id)
    db.add(link)
    db.commit()
    return link, None

def unlink_battery_from_device(db: Session, device_id: UUID, battery_id: UUID):
    link = db.query(models.DeviceBattery).filter_by(device_id=device_id, battery_id=battery_id).first()
    if not link:
        return False
    db.delete(link)
    db.commit()
    return True
