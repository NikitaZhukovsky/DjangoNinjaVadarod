from ninja.errors import HttpError
from django.http import HttpRequest
from http import HTTPStatus
from django.shortcuts import get_object_or_404
from django.db import transaction
from app.models import Doctor, Hospital, Service
from rest_api.doctors.schemas.input import CreateDoctorInput
from rest_api.doctors.schemas.output import CreateDoctorOutput, ServiceInfoOutput


@transaction.atomic
def create_doctor(request: HttpRequest, payload: CreateDoctorInput) -> tuple[int, CreateDoctorOutput]:
    try:
        hospital = get_object_or_404(Hospital, id=payload.hospital_id)

        doctor = Doctor.objects.create(
            name=payload.name,
            surname=payload.surname,
            patronymic=payload.patronymic,
            hospital=hospital,
            start_time=payload.start_time,
            end_time=payload.end_time
        )

        if payload.service_ids:
            services = Service.objects.filter(id__in=payload.service_ids)
            doctor.services.set(services)

    except Exception as e:
        raise HttpError(HTTPStatus.BAD_REQUEST, str(e))

    return HTTPStatus.CREATED, CreateDoctorOutput(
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
    )