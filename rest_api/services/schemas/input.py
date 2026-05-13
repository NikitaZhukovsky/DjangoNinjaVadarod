from ninja import Schema
from decimal import Decimal


class CreateServiceInput(Schema):
    name: str
    price: Decimal


class UpdateServiceInput(Schema):
    name: str | None = None
    price: Decimal | None = None


class GetServicesListInput(Schema):
    search: str | None = None
    min_price: Decimal | None = None
    max_price: Decimal | None = None


class DeleteServiceInput(Schema):
    service_id: int