const units = {
    length: [
    { name: "Millimeter", value: "mm" },
    { name: "Centimeter", value: "cm" },
    { name: "Decimeter", value: "dm" },
    { name: "Meter", value: "m" },
    { name: "Kilometer", value: "km" },
    { name: "Inch", value: "in" },
    { name: "Foot", value: "ft" },
    { name: "Yard", value: "yd" },
    { name: "Mile", value: "mi" }
    ],
    weight: [
    { name: "Milligram", value: "mg" },
    { name: "Gram", value: "g" },
    { name: "Kilogram", value: "kg" },
    { name: "Ounce", value: "oz" },
    { name: "Pound", value: "lb" }
    ],
    temperature: [
    { name: "Celsius", value: "c" },
    { name: "Fahrenheit", value: "f" },
    { name: "Kelvin", value: "k" }
    ]
};

const categorySelect = document.getElementById("categorySelect");
const fromUnit = document.getElementById("fromUnit");
const toUnit = document.getElementById("toUnit");

function populateUnits(category) {
    fromUnit.innerHTML = "";
    toUnit.innerHTML = "";

    units[category].forEach(unit => {
    const option1 = new Option(unit.name, unit.value);
    const option2 = new Option(unit.name, unit.value);
    fromUnit.add(option1);
    toUnit.add(option2);
    });
}

populateUnits(categorySelect.value);


categorySelect.addEventListener("change", () => {
    populateUnits(categorySelect.value);
});

document.getElementById("converterForm").addEventListener("submit", async function (e) {
    e.preventDefault();

    const formData = new FormData(this);

    const data = {
    category: formData.get("category"),
    value: parseFloat(formData.get("value")),
    from_unit: formData.get("from_unit"),
    to_unit: formData.get("to_unit")
    };

    try {
    const response = await fetch("http://localhost:8000/convert", {
        method: "POST",
        headers: {
        "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    const result = await response.json();
    const formatted = `${data.value}${data.from_unit} = ${result.result}${data.to_unit}`;

    document.getElementById("resultBox").classList.remove("hidden");
    document.getElementById("resultText").innerText = formatted;
    } catch (error) {
    document.getElementById("resultBox").classList.remove("hidden");
    document.getElementById("resultText").innerText = "Error connecting to server.";
    }
});