
from pydantic import BaseModel, Field, conint, constr, condecimal
from typing import List, Optional
from uuid import UUID
from datetime import datetime

# Battery
class BatteryBase(BaseModel):
    name: constr(min_length=1, max_length=100)
    nominal_voltage: condecimal(max_digits=5, decimal_places=2)
    remaining_capacity_pct: conint(ge=0, le=100)
    service_life_months: conint(ge=0)

class BatteryCreate(BatteryBase):
    pass

class BatteryUpdate(BaseModel):
    name: Optional[constr(min_length=1, max_length=100)] = None
    nominal_voltage: Optional[condecimal(max_digits=5, decimal_places=2)] = None
    remaining_capacity_pct: Optional[conint(ge=0, le=100)] = None
    service_life_months: Optional[conint(ge=0)] = None

class BatteryOut(BatteryBase):
    id: UUID
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

# Device
class DeviceBase(BaseModel):
    name: constr(min_length=1, max_length=100)
    firmware_version: constr(min_length=1, max_length=50)
    is_active: bool = True

class DeviceCreate(DeviceBase):
    pass

class DeviceUpdate(BaseModel):
    name: Optional[constr(min_length=1, max_length=100)] = None
    firmware_version: Optional[constr(min_length=1, max_length=50)] = None
    is_active: Optional[bool] = None

class DeviceOut(DeviceBase):
    id: UUID
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

# Linking
class LinkCreate(BaseModel):
    battery_id: UUID

class DeviceWithBatteries(DeviceOut):
    batteries: List[BatteryOut] = []

class BatteryWithDevices(BatteryOut):
    devices: List[DeviceOut] = []
