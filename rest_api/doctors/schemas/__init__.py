from rest_api.doctors.schemas.input import (
    CreateDoctorInput,
    UpdateDoctorInput,
    GetDoctorsListInput,
    DeleteDoctorInput,
    AddServiceToDoctorInput,
    RemoveServiceFromDoctorInput
)
from rest_api.doctors.schemas.output import (
    CreateDoctorOutput,
    GetDoctorOutput,
    GetDoctorsListOutput,
    UpdateDoctorOutput,
    DeleteDoctorOutput,
    AddServiceToDoctorOutput,
    RemoveServiceFromDoctorOutput,
    ServiceInfoOutput,
    ErrorOutput
)

__all__ = [
    'CreateDoctorInput',
    'UpdateDoctorInput',
    'GetDoctorsListInput',
    'DeleteDoctorInput',
    'AddServiceToDoctorInput',
    'RemoveServiceFromDoctorInput',
    'CreateDoctorOutput',
    'GetDoctorOutput',
    'GetDoctorsListOutput',
    'UpdateDoctorOutput',
    'DeleteDoctorOutput',
    'AddServiceToDoctorOutput',
    'RemoveServiceFromDoctorOutput',
    'ServiceInfoOutput',
    'ErrorOutput'
]