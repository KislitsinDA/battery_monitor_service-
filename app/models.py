
import uuid
from sqlalchemy import Column, String, Boolean, Integer, Numeric, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class DeviceBattery(Base):
    __tablename__ = "device_batteries"
    device_id = Column(UUID(as_uuid=True), ForeignKey("devices.id", ondelete="CASCADE"), primary_key=True)
    battery_id = Column(UUID(as_uuid=True), ForeignKey("batteries.id", ondelete="CASCADE"), primary_key=True)
    __table_args__ = (
        UniqueConstraint("device_id", "battery_id", name="uq_device_battery"),
    )

class Device(Base):
    __tablename__ = "devices"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), unique=True, nullable=False)
    firmware_version = Column(String(50), nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    batteries = relationship("Battery", secondary="device_batteries", back_populates="devices", passive_deletes=True)

class Battery(Base):
    __tablename__ = "batteries"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), unique=True, nullable=False)
    nominal_voltage = Column(Numeric(5,2), nullable=False)
    remaining_capacity_pct = Column(Integer, nullable=False)
    service_life_months = Column(Integer, nullable=False)    # lifespan in months
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    devices = relationship("Device", secondary="device_batteries", back_populates="batteries", passive_deletes=True)
