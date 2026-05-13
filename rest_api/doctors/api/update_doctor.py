from ninja.errors import HttpError
from django.http import HttpRequest
from django.shortcuts import get_object_or_404
from django.db import transaction
from http import HTTPStatus
from app.models import Doctor, Service, Hospital
from rest_api.doctors.schemas.input import UpdateDoctorInput
from rest_api.doctors.schemas.output import UpdateDoctorOutput, ServiceInfoOutput


@transaction.atomic
def update_doctor(request: HttpRequest, doctor_id: int, payload: UpdateDoctorInput) -> tuple[int, UpdateDoctorOutput]:
    try:
        doctor = get_object_or_404(Doctor, id=doctor_id)

        for field, value in payload.model_dump(exclude_unset=True).items():
            if field in ['hospital_id', 'service_ids']:
                continue
            setattr(doctor, field, value)

        if 'hospital_id' in payload.model_dump(exclude_unset=True):
            hospital = get_object_or_404(Hospital, id=payload.hospital_id)
            doctor.hospital = hospital

        if 'service_ids' in payload.model_dump(exclude_unset=True):
            services = Service.objects.filter(id__in=payload.service_ids)
            doctor.services.set(services)

        doctor.save()
        doctor.refresh_from_db()

    except Exception as e:
        raise HttpError(HTTPStatus.BAD_REQUEST, str(e))

    return HTTPStatus.OK, UpdateDoctorOutput(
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