from ninja import Query
from django.http import HttpRequest
from http import HTTPStatus
from ninja.errors import HttpError
from typing import List
from django.db import models
from app.models import Doctor
from rest_api.doctors.schemas.input import GetDoctorsListInput
from rest_api.doctors.schemas.output import GetDoctorsListOutput, ServiceInfoOutput


def get_doctors_list(request: HttpRequest, filters: GetDoctorsListInput = Query(...)) -> tuple[int, List[GetDoctorsListOutput]]:
    try:
        doctors = Doctor.objects.all().select_related('hospital').prefetch_related('services')

        if filters.hospital_id:
            doctors = doctors.filter(hospital_id=filters.hospital_id)

        if filters.service_id:
            doctors = doctors.filter(services__id=filters.service_id)

        if filters.search:
            doctors = doctors.filter(
                models.Q(name__icontains=filters.search) |
                models.Q(surname__icontains=filters.search) |
                models.Q(patronymic__icontains=filters.search)
            )

        if filters.from_time:
            doctors = doctors.filter(start_time__gte=filters.from_time)

        if filters.to_time:
            doctors = doctors.filter(end_time__lte=filters.to_time)

        result = []
        for doctor in doctors:
            result.append(GetDoctorsListOutput(
                id=doctor.id,
                name=doctor.name,
                surname=doctor.surname,
                patronymic=doctor.patronymic,
                hospital_id=doctor.hospital.id,
                hospital_name=doctor.hospital.name,
                start_time=doctor.start_time,
                end_time=doctor.end_time,
                services=[ServiceInfoOutput.from_orm(service) for service in doctor.services.all()],
                created_at=doctor.created_at,
                updated_at=doctor.updated_at
            ))
    except Exception as e:
        raise HttpError(HTTPStatus.BAD_REQUEST, str(e))

    return HTTPStatus.OK, result