from app.schemas import LengthUnit, WeightUnit, TempUnit, CONVERSION_FACTORS_LENGTH, CONVERSION_FACTORS_WEIGHT

def convert_units(category: str, value: float, from_unit: str, to_unit: str):
    match category:
        case "length":
            return convert_length(value, LengthUnit(from_unit), LengthUnit(to_unit))
        
        case "weight":
            return convert_weight(value, WeightUnit(from_unit), WeightUnit(to_unit))
        
        case "temperature":
            return convert_temperature(value, TempUnit(from_unit), TempUnit(to_unit))
        
        case _: raise TypeError("Invalid category")


def convert_length(value: float, from_unit: LengthUnit, to_unit: LengthUnit) -> float:
    base = value * CONVERSION_FACTORS_LENGTH[from_unit.value]
    result = base / CONVERSION_FACTORS_LENGTH[to_unit.value]
    return round(result, 2)

def convert_weight(value: float, from_unit: WeightUnit, to_unit: WeightUnit) -> float:
    base = value * CONVERSION_FACTORS_WEIGHT[from_unit.value]
    result = base / CONVERSION_FACTORS_WEIGHT[to_unit.value]
    return round(result, 3)


def celsius_to_kelvin(value: float) -> float:
    return value + 273.15

def kelvin_to_celsius(value: float) -> float:
    return value - 273.15

def fahrenheit_to_kelvin(value: float) -> float:
    return (value + 459.67) * 5 / 9

def kelvin_to_fahrenheit(value: float) -> float:
    return (value * 9 / 5) - 459.67

TO_KELVIN = {
    TempUnit.celsius: celsius_to_kelvin,
    TempUnit.farenheit: fahrenheit_to_kelvin,
    TempUnit.kelvin: lambda x: x,
}

FROM_KELVIN = {
    TempUnit.celsius: kelvin_to_celsius,
    TempUnit.farenheit: kelvin_to_fahrenheit,
    TempUnit.kelvin: lambda x: x,
}

def convert_temperature(value: float, from_unit: TempUnit, to_unit: TempUnit) -> int:

    kelvin = TO_KELVIN[from_unit](value)
    result = FROM_KELVIN[to_unit](kelvin)
    return round(result, 3)
