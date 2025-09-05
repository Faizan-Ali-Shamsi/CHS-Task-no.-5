import requests

base_url = "https://api.openweathermap.org/data/2.5/weather"
api_key = "a789cc51ce3ea391f8041264c03cb76d"


def get_weather(city):
    url = f"{base_url}?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        temp = data['main']['temp']
        humidity = data['main']['humidity']
        condition = data['weather'][0]['description']

        print(f"City: {city}")
        print(f"Temperature: {temp}°C")
        print(f"Humidity: {humidity}%")
        print(f"Weather Description: {condition}")

    else:
        print("Error:", response.status_code,
              "City not found or API request failed.")


if __name__ == "__main__":
    city = input("Enter city name: ")
    get_weather(city)
