from ninja import Schema


class CreateHospitalInput(Schema):
    name: str
    address: str


class UpdateHospitalInput(Schema):
    name: str | None = None
    address: str | None = None


class GetHospitalsListInput(Schema):
    search: str | None = None
    ordering: str | None = None


class DeleteHospitalInput(Schema):
    hospital_id: int