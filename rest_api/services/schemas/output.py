from ninja import Schema
from datetime import datetime
from decimal import Decimal
from typing import Optional


class CreateServiceOutput(Schema):
    id: int
    name: str
    price: Decimal
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class GetServiceOutput(Schema):
    name: str
    price: Decimal
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class GetServicesListOutput(Schema):
    id: int
    name: str
    price: Decimal
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class UpdateServiceOutput(Schema):
    id: int
    name: str
    price: Decimal
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class DeleteServiceOutput(Schema):
    message: str
    service_id: int


class ErrorOutput(Schema):
    error: str
    details: Optional[str] = None