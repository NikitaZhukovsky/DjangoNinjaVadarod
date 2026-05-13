from ninja.errors import HttpError
from django.http import HttpRequest
from django.shortcuts import get_object_or_404
from http import HTTPStatus
from app.models import Doctor, Service
from rest_api.doctors.schemas.input import RemoveServiceFromDoctorInput
from rest_api.doctors.schemas.output import RemoveServiceFromDoctorOutput


def remove_service_from_doctor(request: HttpRequest, doctor_id: int,
                               data: RemoveServiceFromDoctorInput) -> tuple[int, RemoveServiceFromDoctorOutput]:
    try:
        doctor = get_object_or_404(Doctor, id=doctor_id)
        service = get_object_or_404(Service, id=data.service_id)
        doctor.services.remove(service)
    except Exception as e:
        raise HttpError(HTTPStatus.BAD_REQUEST, str(e))

    return HTTPStatus.OK, RemoveServiceFromDoctorOutput(
        message="Услуга успешно удалена",
        doctor_id=doctor_id,
        service_id=service.id,
        service_name=service.name
    )