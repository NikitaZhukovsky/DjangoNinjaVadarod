from ninja import Query
from django.http import HttpRequest
from app.models import Hospital
from rest_api.hospitals.schemas.input import GetHospitalsListInput
from rest_api.hospitals.schemas.output import GetHospitalsListOutput
from ninja.errors import HttpError
from http import HTTPStatus


def get_hospitals_list(request: HttpRequest, filters: GetHospitalsListInput = Query(...)) -> tuple[
    int, list[GetHospitalsListOutput]]:

    try:
        hospitals = Hospital.objects.all()
        if filters.search:
            hospitals = hospitals.filter(name__icontains=filters.search)

        if filters.ordering:
            hospitals = hospitals.order_by(filters.ordering)
    except Exception as e:
        raise HttpError(HTTPStatus.BAD_REQUEST, str(e))

    return HTTPStatus.OK, list(hospitals)