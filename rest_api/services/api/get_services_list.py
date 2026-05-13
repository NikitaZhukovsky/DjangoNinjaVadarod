from ninja import Query
from django.http import HttpRequest
from http import HTTPStatus
from ninja.errors import HttpError
from app.models import Service
from rest_api.services.schemas.input import GetServicesListInput
from rest_api.services.schemas.output import GetServicesListOutput


def get_services_list(request: HttpRequest, filters: GetServicesListInput = Query(...)) -> tuple[int,
list[GetServicesListOutput]]:
    try:
        services = Service.objects.all()

        if filters.search:
            services = services.filter(name__icontains=filters.search)

        if filters.min_price:
            services = services.filter(price__gte=filters.min_price)

        if filters.max_price:
            services = services.filter(price__lte=filters.max_price)

    except Exception as e:
        raise HttpError(HTTPStatus.BAD_REQUEST, str(e))

    return HTTPStatus.OK, list(services)