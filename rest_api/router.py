from ninja import Router
from rest_api.hospitals.api.create_hospital import create_hospital
from rest_api.hospitals.api.get_hospitals_list import get_hospitals_list
from rest_api.hospitals.api.get_hospital import get_hospital
from rest_api.hospitals.api.update_hospital import update_hospital
from rest_api.hospitals.api.delete_hospital import delete_hospital
from rest_api.services.api.create_service import create_service
from rest_api.services.api.get_services_list import get_services_list
from rest_api.services.api.get_service import get_service
from rest_api.services.api.update_service import update_service
from rest_api.services.api.delete_service import delete_service
from rest_api.doctors.api.create_doctor import create_doctor
from rest_api.doctors.api.get_doctors_list import get_doctors_list
from rest_api.doctors.api.get_doctor import get_doctor
from rest_api.doctors.api.update_doctor import update_doctor
from rest_api.doctors.api.delete_doctor import delete_doctor
from rest_api.doctors.api.add_service_to_doctor import add_service_to_doctor
from rest_api.doctors.api.remove_service_from_doctor import remove_service_from_doctor

from rest_api.hospitals.schemas.output import (
    CreateHospitalOutput, GetHospitalOutput,
    GetHospitalsListOutput, UpdateHospitalOutput, DeleteHospitalOutput
)
from rest_api.services.schemas.output import (
    CreateServiceOutput, GetServiceOutput,
    GetServicesListOutput, UpdateServiceOutput, DeleteServiceOutput
)
from rest_api.doctors.schemas.output import (
    CreateDoctorOutput, GetDoctorOutput,
    GetDoctorsListOutput, UpdateDoctorOutput, DeleteDoctorOutput,
    AddServiceToDoctorOutput, RemoveServiceFromDoctorOutput
)

router = Router()

router.add_api_operation(
    "/hospitals",
    ["POST"],
    create_hospital,
    response={201: CreateHospitalOutput},
    tags=["hospitals"]
)

router.add_api_operation(
    "/hospitals",
    ["GET"],
    get_hospitals_list,
    response={200: list[GetHospitalsListOutput]},
    tags=["hospitals"]
)

router.add_api_operation(
    "/hospitals/{hospital_id}",
    ["GET"],
    get_hospital,
    response={200: GetHospitalOutput},
    tags=["hospitals"]
)

router.add_api_operation(
    "/hospitals/{hospital_id}",
    ["PATCH"],
    update_hospital,
    response={200: UpdateHospitalOutput},
    tags=["hospitals"]
)

router.add_api_operation(
    "/hospitals/{hospital_id}",
    ["DELETE"],
    delete_hospital,
    response={200: DeleteHospitalOutput},
    tags=["hospitals"]
)

router.add_api_operation(
    "/services",
    ["POST"],
    create_service,
    response={201: CreateServiceOutput},
    tags=["services"]
)

router.add_api_operation(
    "/services",
    ["GET"],
    get_services_list,
    response={200: list[GetServicesListOutput]},
    tags=["services"]
)

router.add_api_operation(
    "/services/{service_id}",
    ["GET"],
    get_service,
    response={200: GetServiceOutput},
    tags=["services"]
)

router.add_api_operation(
    "/services/{service_id}",
    ["PATCH"],
    update_service,
    response={200: UpdateServiceOutput},
    tags=["services"]
)

router.add_api_operation(
    "/services/{service_id}",
    ["DELETE"],
    delete_service,
    response={200: DeleteServiceOutput},
    tags=["services"]
)

router.add_api_operation(
    "/doctors",
    ["POST"],
    create_doctor,
    response={201: CreateDoctorOutput},
    tags=["doctors"]
)

router.add_api_operation(
    "/doctors",
    ["GET"],
    get_doctors_list,
    response={200: list[GetDoctorsListOutput]},
    tags=["doctors"]
)

router.add_api_operation(
    "/doctors/{doctor_id}",
    ["GET"],
    get_doctor,
    response={200: GetDoctorOutput},
    tags=["doctors"]
)

router.add_api_operation(
    "/doctors/{doctor_id}",
    ["PATCH"],
    update_doctor,
    response={200: UpdateDoctorOutput},
    tags=["doctors"]
)

router.add_api_operation(
    "/doctors/{doctor_id}",
    ["DELETE"],
    delete_doctor,
    response={200: DeleteDoctorOutput},
    tags=["doctors"]
)

router.add_api_operation(
    "/doctors/{doctor_id}/services",
    ["POST"],
    add_service_to_doctor,
    response={200: AddServiceToDoctorOutput},
    tags=["doctors"]
)

router.add_api_operation(
    "/doctors/{doctor_id}/services",
    ["DELETE"],
    remove_service_from_doctor,
    response={200: RemoveServiceFromDoctorOutput},
    tags=["doctors"]
)