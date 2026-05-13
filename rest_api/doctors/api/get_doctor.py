from ninja.errors import HttpError
from django.http import HttpRequest
from http import HTTPStatus
from django.shortcuts import get_object_or_404
from app.models import Doctor
from rest_api.doctors.schemas.output import GetDoctorOutput, ServiceInfoOutput


def get_doctor(request: HttpRequest, doctor_id: int) -> tuple[int, GetDoctorOutput]:
    doctor = get_object_or_404(
        Doctor.objects.select_related('hospital').prefetch_related('services'),
        id=doctor_id
    )

    return HTTPStatus.OK, GetDoctorOutput(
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