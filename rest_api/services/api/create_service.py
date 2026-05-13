from ninja.errors import HttpError
from django.http import HttpRequest
from http import HTTPStatus
from django.db import transaction
from app.models import Service
from rest_api.services.schemas.input import CreateServiceInput
from rest_api.services.schemas.output import CreateServiceOutput

@transaction.atomic
def create_service(request: HttpRequest, payload: CreateServiceInput) -> CreateServiceOutput:

    try:
        service = Service.objects.create(
            name=payload.name,
            price=payload.price
        )
    except Exception as e:
        raise HttpError(HTTPStatus.BAD_REQUEST, str(e))

    return HTTPStatus.CREATED, service