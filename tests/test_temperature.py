import pytest
from app.schemas import TempUnit
from app.services import convert_temperature


@pytest.mark.parametrize("from_unit,to_unit", [
    (f, t) for f in TempUnit for t in TempUnit
])
def test_temperature_conversions(client, from_unit, to_unit):
    value = 25.0
    expected = convert_temperature(value, from_unit, to_unit)

    response = client.post("/convert", json={
        "category": "temperature",
        "value": value,
        "from_unit": from_unit,
        "to_unit": to_unit
    })

    assert response.status_code == 200
    assert pytest.approx(response.json()["result"], rel=1e-6) == expected