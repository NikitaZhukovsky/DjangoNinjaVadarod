from ninja.errors import HttpError
from http import HTTPStatus
from django.http import HttpRequest
from django.shortcuts import get_object_or_404
from app.models import Service
from rest_api.services.schemas.output import GetServiceOutput


def get_service(request: HttpRequest, service_id: int) -> GetServiceOutput:
    service = get_object_or_404(Service, id=service_id)
    return HTTPStatus.OK, service