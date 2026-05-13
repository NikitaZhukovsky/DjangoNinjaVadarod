from ninja.errors import HttpError
from http import HTTPStatus
from django.http import HttpRequest
from django.shortcuts import get_object_or_404
from app.models import Hospital
from rest_api.hospitals.schemas.output import DeleteHospitalOutput


def delete_hospital(request: HttpRequest, hospital_id: int) -> DeleteHospitalOutput:
    hospital = get_object_or_404(Hospital, id=hospital_id).delete()

    return HTTPStatus.OK, DeleteHospitalOutput(
        message=f"Поликлиника успешно удалена",
        hospital_id=hospital_id
    )