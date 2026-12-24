import requests

URL = "https://jsonplaceholder.typicode.com/users/1"

try:
    response = requests.get(URL, timeout=10)
    response.raise_for_status()
    data = response.json()

    print("Status code:", response.status_code)
    print("Name:", data["name"])
    print("Username:", data["username"])
    print("Email:", data["email"])
    print("City:", data["address"]["city"])
    print("Company:", data["company"]["name"])
except requests.exceptions.ConnectionError:
    print("Error: No internet connection.")
except requests.exceptions.Timeout:
    print("Error: The request timed out.")
except requests.exceptions.HTTPError as error:
    print("Error: Bad response from the server:", error)
except requests.exceptions.RequestException as error:
    print("Error: Something went wrong:", error)