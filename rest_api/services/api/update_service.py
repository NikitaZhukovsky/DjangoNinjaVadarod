from ninja.errors import HttpError
from django.http import HttpRequest
from django.shortcuts import get_object_or_404
from django.db import transaction
from app.models import Service
from rest_api.services.schemas.input import UpdateServiceInput
from rest_api.services.schemas.output import UpdateServiceOutput
from http import HTTPStatus


@transaction.atomic
def update_service(request: HttpRequest, service_id: int, payload: UpdateServiceInput) -> tuple[
    int, UpdateServiceOutput]:
    service = get_object_or_404(Service, id=service_id)

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(service, field, value)

    service.save()

    return HTTPStatus.OK, service