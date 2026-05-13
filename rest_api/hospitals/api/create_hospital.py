from ninja.errors import HttpError
from django.http import HttpRequest
from http import HTTPStatus
from app.models import Hospital
from django.db import transaction
from rest_api.hospitals.schemas.input import CreateHospitalInput
from rest_api.hospitals.schemas.output import CreateHospitalOutput

@transaction.atomic
def create_hospital(request: HttpRequest, payload: CreateHospitalInput) -> CreateHospitalOutput:

    try:
        hospital = Hospital.objects.create(
            name=payload.name,
            address=payload.address
        )

    except Exception as e:
        raise HttpError(HTTPStatus.BAD_REQUEST, str(e))

    return HTTPStatus.CREATED, hospital