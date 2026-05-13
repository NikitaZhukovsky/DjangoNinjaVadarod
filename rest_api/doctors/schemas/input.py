from ninja import Schema
from datetime import time


class CreateDoctorInput(Schema):
    name: str
    surname: str
    patronymic: str = ""
    hospital_id: int
    start_time: time
    end_time: time
    service_ids: list[int] = []


class UpdateDoctorInput(Schema):
    name: str | None = None
    surname: str | None = None
    patronymic: str | None = None
    hospital_id: int | None = None
    start_time: time | None = None
    end_time: time | None = None
    service_ids: list[int] | None = None


class GetDoctorsListInput(Schema):
    hospital_id: int | None = None
    service_id: int | None = None
    search: str | None = None
    from_time: str | None = None
    to_time: str | None = None


class DeleteDoctorInput(Schema):
    doctor_id: int


class AddServiceToDoctorInput(Schema):
    service_id: int


class RemoveServiceFromDoctorInput(Schema):
    service_id: int