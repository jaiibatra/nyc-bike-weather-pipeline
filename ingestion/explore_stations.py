import requests

url = "https://gbfs.lyft.com/gbfs/1.1/bkn/en/station_information.json"

response = requests.get(url) # Downloading the page
data = response.json() # Turning the JSON into a Python dictionary

stations = data["data"]["stations"]
print("Number of stations:", len(stations))
print("First station:", stations[0]["name"])