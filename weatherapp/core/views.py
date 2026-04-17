from django.shortcuts import render
from django.utils import timezone
from django.core.cache import cache
import requests

# Helper functions
def get_citystate(ip):
    fallback = {'city': 'London', 'state': 'England'}
    
    if not ip: 
        return fallback

    try:
        response = requests.get(f'https://ipapi.co/{ip}/json/', timeout=5)
        response.raise_for_status()

        data = response.json()
        city_state = {
            'city': data.get('city', 'London'), # Default to London if no location found
            'state': data.get('region', 'England')
            } 
        return city_state
    except requests.exceptions.Timeout:
        print(f"Timeout fetching location for IP {ip}")
        return fallback
    except requests.exceptions.RequestException as e:
        print(f"Request error fetching location: {e}")
        return fallback
    except ValueError:
        print("Invalid JSON response from ipapi.co")
        return fallback

def get_weather_data(ip):
    try:
        location = get_citystate(ip)
        city = location['city']

        weather_response = requests.get(f'https://wttr.in/{city}?format=j1', timeout=5)
        weather_response.raise_for_status()

        weather_data = weather_response.json()
        return weather_data
    except requests.exceptions.Timeout:
        print(f"Timeout fetching weather for city {city}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Request error fetching weather: {e}")
        return None
    except ValueError:
        print("Invalid JSON response from wttr.in")
        return None

# Main views
def index(request):
    try:
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip_address = x_forwarded_for.split(',')[0]
        else:
            ip_address = request.META.get('REMOTE_ADDR')
    
        data = get_weather_data(ip_address)
        location = get_citystate(ip_address)

        if data is None:
            return render(request, 'index.html', {
                'city': location['city'],
                'state': location['state'],
                'error': 'Unable to fetch weather data. Please try again later.'
            })
        
        # Extract metadata
        current = data['current_condition'][0]
        area = data['nearest_area'][0]
        astronomy = data['weather'][0]['astronomy'][0]
        hourly_now = data['weather'][0]['hourly'][0]
        current_time = timezone.now() 

        # Parse data
        context = {
            'observation_time': current_time,
            'temp_F': current.get('temp_F', ''),
            'longitude': area.get('longitude', ''),
            'latitude': area.get('latitude', ''),
            'moon_phase': astronomy.get('moon_phase', ''),
            'moon_rise': astronomy.get('moonrise', ''),
            'sun_rise': astronomy.get('sunrise', ''),
            'sun_set': astronomy.get('sunset', ''),
            'moon_set': astronomy.get('moonset', ''),
            'uvIndex': hourly_now.get('uvIndex', ''),
            'precipitation': hourly_now.get('precipInches', ''),
            'chance_of_rain': hourly_now.get('chanceofrain', ''),
            'wind_speed_mph': hourly_now.get('windspeedMiles', ''),
            'feels_like_F': hourly_now.get('FeelsLikeF', ''),
            'wind_direction': hourly_now.get('winddir16Point', '')
        }
        return render(request, 'index.html', {
            'city': location['city'], 
            'state': location['state'], 
            'context': context
            })
    except Exception as e:
        print("Unexpected error in index view")
        return render(request, 'index.html', {
            'error': 'An unexpected error occured. Please try again later.'
        })