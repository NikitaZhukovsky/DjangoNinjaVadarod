from ninja.errors import HttpError
from django.http import HttpRequest
from http import HTTPStatus
from django.shortcuts import get_object_or_404
from app.models import Hospital
from rest_api.hospitals.schemas.output import GetHospitalOutput


def get_hospital(request: HttpRequest, hospital_id: int) -> GetHospitalOutput:
    hospital = get_object_or_404(Hospital, id=hospital_id)
    return HTTPStatus.OK, hospital
