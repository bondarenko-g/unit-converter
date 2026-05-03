# 🔄 Unit Converter

## 📖 Description
A simple and efficient unit converter application that allows users to convert between various units of measurement.

## ✨ Features
- 🔢 Convert between multiple unit types (length, weight, temperature)
- 🖥️ User-friendly interface
- ⚡ Fast and accurate conversions
- 📱 Responsive design

## Technologies Used
- 🐍 Python, FastAPI 
- 🌐 HTML, CSS, JavaScript

## 🚀 Setup and Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/bondarenko-g/unit-converter.git
   ```
2. Navigate to the project directory:
   ```bash
   cd unit-converter
   ```
3. Install dependencies:
   ```bash
   python install -r requirements.txt
   ```
4. Start the application:
   ```bash
   python app/main.py
   ```
The application will be served at `http://127.0.0.1:8000`

## 🐳 Running as a Docker container
1. Build the Docker image:
   ```bash
   docker build -t unit-converter .
   ```
2. Run the container:
   ```bash
   docker -d -p 8000:8000 unit-converter
   ```

## How to Use
1. Open your browser and go to `http://127.0.0.1:8000`
2. Select the type of unit you want to convert (e.g., length, weight).
3. Enter the value and select the units to convert from and to.
4. View the converted result instantly. ⚡

## 🤝 Contributing
Feel free to contribute or suggest improvements!


## Inspiration
[roadmap.sh](https://roadmap.sh/projects/unit-converter)