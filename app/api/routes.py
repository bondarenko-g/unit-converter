from fastapi import APIRouter

from app.schemas import ConversionRequestSchema
from app.services import convert_units

router = APIRouter()


@router.post("/convert")
async def convert_units_api(data: ConversionRequestSchema):
    result = convert_units(
        data.category,
        data.value,
        data.from_unit,
        data.to_unit
    )
    return {"result": result}
