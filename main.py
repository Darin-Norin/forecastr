import requests
from print_color import print as printc

def get_and_print_forecast():
    api = "https://api.weather.gov/"
    geo = "http://ip-api.com/json"

    location = requests.get(geo)
    geo_json = location.json()

    if geo_json['status'] == "success":
        lat = geo_json['lat']
        lon = geo_json['lon']
        point = requests.get(f"{api}points/{lat},{lon}")
        if point.status_code < 300:
            req_json = point.json()
            station = req_json['properties']['gridId']
            gridX = req_json['properties']['gridX']
            gridY = req_json['properties']['gridY']
            for_req = requests.get(f"{api}gridpoints/{station}/{gridX},{gridY}/forecast")
            forecast = for_req.json()
            print(f"\n{req_json['properties']['relativeLocation']['properties']['city']}, {req_json['properties']['relativeLocation']['properties']['state']}\n")
            for i in range(13):
                printc(forecast['properties']['periods'][i]['detailedForecast'], tag=forecast['properties']['periods'][i]['name'], tag_color="cyan", color="white")
        else:
            html_code(point.status_code)
    else:
        print(f"{geo_json['status']}: {geo_json['message']}")

def html_code(status):
    match status:
        case 400:
            printc(req.status_code, tag="Bad request", tag_color="red", color="white")
        case 404:
            printc(req.status_code, tag="Not found", tag_color="red", color="white")
        case _:
            printc(req.status_code, tag="Error", tag_color="red", color="white")

if __name__ == "__main__":
    get_and_print_forecast()
