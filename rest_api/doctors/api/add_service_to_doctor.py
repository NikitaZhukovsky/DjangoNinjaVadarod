from ninja.errors import HttpError
from django.http import HttpRequest
from django.shortcuts import get_object_or_404
from http import HTTPStatus
from app.models import Doctor, Service
from rest_api.doctors.schemas.input import AddServiceToDoctorInput
from rest_api.doctors.schemas.output import AddServiceToDoctorOutput


def add_service_to_doctor(request: HttpRequest, doctor_id: int,
                          data: AddServiceToDoctorInput) -> tuple[int, AddServiceToDoctorOutput]:
    try:
        doctor = get_object_or_404(Doctor, id=doctor_id)
        service = get_object_or_404(Service, id=data.service_id)
        doctor.services.add(service)
    except Exception as e:
        raise HttpError(HTTPStatus.BAD_REQUEST, str(e))

    return HTTPStatus.OK, AddServiceToDoctorOutput(
        message="Услуга успешно добавлена",
        doctor_id=doctor_id,
        service_id=service.id,
        service_name=service.name
    )