from ninja import Schema
from datetime import datetime


class CreateHospitalOutput(Schema):
    id: int
    name: str
    address: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class GetHospitalOutput(Schema):
    name: str
    address: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class GetHospitalsListOutput(Schema):
    id: int
    name: str
    address: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class UpdateHospitalOutput(Schema):
    id: int
    name: str
    address: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class DeleteHospitalOutput(Schema):
    message: str
    hospital_id: int


class ErrorOutput(Schema):
    error: str
    details: str | None = None