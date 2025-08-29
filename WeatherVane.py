import requests 
import pprint 
api_key = '376e2c6d85528d2cb1849f2809f6ea94'
city_name = 'Cape Coast'
url = f'http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}'
try:
    response = requests.get(url)
    response.raise_for_status()
    # pprint.pprint(response.json())
    weather_data = response.json()
    # print(f""" weather report for country:
    # coordinate = {weather_data['coord']}
    # longitude = {weather_data['coord']['lon']}
    # latitude = {weather_data['coord']['lat']}
    # country = {weather_data['sys']['country']}
# """)
    wind = {weather_data['wind']['speed']}
    Humidity = {weather_data['main']['humidity']}
    country = {weather_data['sys']['country']}
    sea_level = {weather_data['main']['sea_level']}
    temperature = {weather_data['main']['temp']}
    timezone = {weather_data['timezone']}

    print(f'''
    weather report for {country}:
    Wind speed: {wind}m/s
    Humidity levels: {Humidity}%
    Sea level: {sea_level}m
    Temperature: {temperature}K
    Time Zone: {timezone}seconds
''')
except requests.exceptions.RequestException:
    print('Error: Unable to fetch weather data. Please check your network or city name.')
