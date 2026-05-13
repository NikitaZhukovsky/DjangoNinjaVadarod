from ninja import NinjaAPI
from rest_api.router import router

api = NinjaAPI(
    title="Medical Clinic API",
    version="1.0.0",
    description="API для управления поликлиниками, врачами и услугами",
    docs_url="/docs",
    docs_decorator=None
)

api.add_router("/", router)