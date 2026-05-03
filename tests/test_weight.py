from app.schemas import WeightUnit
from app.services import convert_weight
import pytest


@pytest.mark.parametrize("from_unit,to_unit", [
    (f, t) for f in WeightUnit for t in WeightUnit
])
def test_weight_conversions(client, from_unit, to_unit):
    value = 55.5
    expected = convert_weight(value, from_unit, to_unit)

    response = client.post("/convert", json={
        "category": "weight",
        "value": value,
        "from_unit": from_unit,
        "to_unit": to_unit
    })

    assert response.status_code == 200
    assert pytest.approx(response.json()["result"], rel=1e-6) == expected