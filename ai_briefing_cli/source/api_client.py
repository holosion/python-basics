import json
from urllib.request import urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError, URLError

# fucntion to get the cordinates of cities from the api
def get_coordinates(city_name:str) -> tuple[float, float]:
    # creating a base url for the api
    base_url = "https://geocoding-api.open-meteo.com/v1/search"

    # creating parameters for the api request
    params = urlencode({"name": city_name,"count": 1})




    url = f"{base_url}?{params}" # Construct the full URL with the query parameters

    #Handling errors that may occur during the api request
    try:
        with urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))
            results = data.get("results", [])
            if  not results:
                return None

            location = results[0]
            latitude = float(location["latitude"])
            longitude = float(location["longitude"])
            return(latitude, longitude)
    except(HTTPError, URLError, TimeoutError, KeyError, ValueError):
        return None
