from rest_api.hospitals.schemas.input import (
    CreateHospitalInput,
    UpdateHospitalInput,
    GetHospitalsListInput,
    DeleteHospitalInput
)
from rest_api.hospitals.schemas.output import (
    CreateHospitalOutput,
    GetHospitalOutput,
    GetHospitalsListOutput,
    UpdateHospitalOutput,
    DeleteHospitalOutput,
    ErrorOutput
)

__all__ = [
    'CreateHospitalInput',
    'UpdateHospitalInput',
    'GetHospitalsListInput',
    'DeleteHospitalInput',
    'CreateHospitalOutput',
    'GetHospitalOutput',
    'GetHospitalsListOutput',
    'UpdateHospitalOutput',
    'DeleteHospitalOutput',
    'ErrorOutput'
]