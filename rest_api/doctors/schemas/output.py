from ninja import Schema
from datetime import datetime, time
from decimal import Decimal


class ServiceInfoOutput(Schema):
    id: int
    name: str
    price: Decimal

    class Config:
        from_attributes = True


class CreateDoctorOutput(Schema):
    id: int
    name: str
    surname: str
    patronymic: str
    hospital_id: int
    hospital_name: str | None = None
    start_time: time
    end_time: time
    services: list[ServiceInfoOutput] = []
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class GetDoctorOutput(Schema):
    name: str
    surname: str
    patronymic: str
    hospital_id: int
    hospital_name: str | None = None
    start_time: time
    end_time: time
    services: list[ServiceInfoOutput] = []
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class GetDoctorsListOutput(Schema):
    id: int
    name: str
    surname: str
    patronymic: str
    hospital_id: int
    hospital_name: str | None = None
    start_time: time
    end_time: time
    services: list[ServiceInfoOutput] = []
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class UpdateDoctorOutput(Schema):
    id: int
    name: str
    surname: str
    patronymic: str
    hospital_id: int
    hospital_name: str | None = None
    start_time: time
    end_time: time
    services: list[ServiceInfoOutput] = []
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class DeleteDoctorOutput(Schema):
    message: str
    doctor_id: int


class AddServiceToDoctorOutput(Schema):
    message: str
    doctor_id: int
    service_id: int
    service_name: str


class RemoveServiceFromDoctorOutput(Schema):
    message: str
    doctor_id: int
    service_id: int
    service_name: str


class ErrorOutput(Schema):
    error: str
    details: str | None = None