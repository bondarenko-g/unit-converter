from app.schemas import LengthUnit
from app.services import convert_length
import pytest

@pytest.mark.parametrize("from_unit,to_unit", [
    (f, t) for f in LengthUnit for t in LengthUnit
])
def test_length_conversions(client, from_unit, to_unit):
    value = 204.2
    expected = convert_length(value, from_unit, to_unit)

    response = client.post("/convert", json={
        "category": "length",
        "value": value,
        "from_unit": from_unit,
        "to_unit": to_unit
    })

    assert response.status_code == 200
    assert pytest.approx(response.json()["result"], rel=1e-6) == expected

def test_mm_to_cm(client):
    conversion_schema = {
        "category": "length",
        "value": 204.2,
        "from_unit": "mm",
        "to_unit": "cm"
    }
    response = client.post("/convert", json=conversion_schema)
    assert response.status_code == 200
    assert response.json() == {"result": 20.42}
