from ninja.errors import HttpError
from http import HTTPStatus
from django.http import HttpRequest
from django.shortcuts import get_object_or_404
from app.models import Service
from rest_api.services.schemas.output import DeleteServiceOutput


def delete_service(request: HttpRequest, service_id: int) -> DeleteServiceOutput:
    service = get_object_or_404(Service, id=service_id).delete()

    return HTTPStatus.OK, DeleteServiceOutput(
        message="Услуга успешно удалена",
        service_id=service_id
    )