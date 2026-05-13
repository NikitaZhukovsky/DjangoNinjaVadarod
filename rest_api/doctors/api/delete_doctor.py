from ninja.errors import HttpError
from django.http import HttpRequest
from http import HTTPStatus
from django.shortcuts import get_object_or_404
from app.models import Doctor
from rest_api.doctors.schemas.output import DeleteDoctorOutput


def delete_doctor(request: HttpRequest, doctor_id: int) -> DeleteDoctorOutput:
    doctor = get_object_or_404(Doctor, id=doctor_id).delete()

    return HTTPStatus.OK, DeleteDoctorOutput(
        message="Доктор успешно удален",
        doctor_id=doctor_id
    )