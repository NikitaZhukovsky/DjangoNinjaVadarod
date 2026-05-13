from ninja.errors import HttpError
from django.http import HttpRequest
from django.shortcuts import get_object_or_404
from django.db import transaction
from app.models import Hospital
from rest_api.hospitals.schemas.input import UpdateHospitalInput
from rest_api.hospitals.schemas.output import UpdateHospitalOutput
from http import HTTPStatus


@transaction.atomic
def update_hospital(request: HttpRequest, hospital_id: int, payload: UpdateHospitalInput) -> tuple[
    int, UpdateHospitalOutput]:
    hospital = get_object_or_404(Hospital, id=hospital_id)

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(hospital, field, value)

    hospital.save()

    return HTTPStatus.OK, hospital