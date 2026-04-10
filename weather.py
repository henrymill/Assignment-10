import requests

API_KEY = "YOUR_API_KEY"  # thay bằng API key bạn đăng ký

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        description = data["weather"][0]["description"]
        temp_kelvin = data["main"]["temp"]
        temp_celsius = temp_kelvin - 273.15
        print(f"Weather in {city}: {description}, {temp_celsius:.2f} °C")
    else:
        print("City not found")

if __name__ == "__main__":
    city = input("Enter city name: ")
    get_weather(city)