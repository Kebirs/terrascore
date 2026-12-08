'''
Script to find:
- sensor ID
'''

import httpx

class AirConditionSensor:
    def __init__(self):
        # base API url
        self.base_url = "https://api.gios.gov.pl/pjp-api/v1/rest"


    def _run(self):
        # pagination run
        total_pages = self.gios_api_total_pages()
        station_id = self.find_station_id(total_pages)
        print(station_id)

        return

    def find_station_id(self, total_pages):
        station_ids = []
        for page in range(0, total_pages):
            url = f"{self.base_url}/station/findAll?page={page}&size=20"
            response = self.http_client(url)
            station_id = self.parse_station_id(response.json())
            station_ids.extend(station_id)
        return station_ids

    def parse_station_id(self, data : dict):
        stations = data["Lista stacji pomiarowych"]
        station_id = [i["Identyfikator stacji"]  for i in stations if i["Nazwa miasta"] == "Bielsko-Biała"]
        return station_id

    def find_senson_id(self, id):
        return


    def gios_api_total_pages(self):
        url = f"{self.base_url}/station/findAll"

        total_pages = int(self.http_client(url).json()["totalPages"])
        return total_pages


    def http_client(self, url):
        r = httpx.get(url)
        return r


if __name__ == "__main__":
    sensor = AirConditionSensor()._run()