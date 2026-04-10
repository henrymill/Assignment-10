import requests

def get_chuck_joke():
    url = "https://api.chucknorris.io/jokes/random"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        print(data["value"])  # chỉ in joke text
    else:
        print("Error fetching joke")

if __name__ == "__main__":
    get_chuck_joke()