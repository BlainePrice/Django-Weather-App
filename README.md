# WeatherApp

A simple weather dashboard built with Django that fetches real-time weather data and automatically detects your location using IP geolocation.

## Features

- **Auto Location Detection** — Uses IP geolocation to automatically detect your current location
- **Real-Time Weather Data** — Fetches current weather conditions from a weather API
- **Simple Dashboard** — Clean, user-friendly interface to view weather information

## Tech Stack

- **Backend:** Django, Python, Requests library
- **APIs:** wttr.in and ipapi.co
- **Frontend:** HTML5, CSS3

## Installation

1. Clone the repository:
```bash
git clone https://github.com/BlainePrice/weatherapp.git
cd weatherapp
```
2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate
```
3. Install dependencies:
```bash
pip install -r requirements.txt
```
4. Create a .env file in the project root:
```bash
SECRET\_KEY=your-django-secret-key
DEBUG=True
```
5. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```
6. Start the development server:
```bash
python manage.py runserver
Visit http:// 127.0.0.1:8000/ to view the weather dashboard locally
```

### Note: The APIs integrated do not currently require an API key.