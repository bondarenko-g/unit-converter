from typing import Generic, Literal, TypeVar
from pydantic import BaseModel, Field
from enum import Enum


class LengthUnit(str, Enum):
    millimeter = "mm"
    centimeter = "cm"
    decimeter = "dm"
    meter = "m"
    kilometer = "km"
    inch = "in"
    foot = "ft"
    yard = "yd"
    mile = "mi"


class WeightUnit(str, Enum):
    milligram = "mg"
    gram = "g"
    kilogram = "kg"
    ounce = "oz"
    pound = "lb"


class TempUnit(str, Enum):
    celsius = "c"
    farenheit = "f"
    kelvin = "k"


CONVERSION_FACTORS_LENGTH = {
    "mm": 0.001,
    "cm": 0.01,
    "dm": 0.1,
    "m": 1.0,
    "km": 1000,
    "in": 0.0254,
    "ft": 0.3048,
    "yd": 0.9144,
    "mi": 1609.34,
}

CONVERSION_FACTORS_WEIGHT = {
    "mg": 1e-6,
    "g": 1e-3,
    "kg": 1.0,
    "oz": 0.0283495,
    "lb": 0.453592,
}


UnitT = TypeVar("UnitT", bound=Enum)

class Conversion(BaseModel, Generic[UnitT]):
    value: float
    from_unit: UnitT
    to_unit: UnitT


class ConversionRequestSchema(BaseModel):
    category: str
    value: float
    from_unit: str
    to_unit: str


class LengthConversion(Conversion[LengthUnit]):
    pass


class WeightConversion(Conversion[WeightUnit]):
    pass


class TemperatureConversion(Conversion[TempUnit]):
    pass
