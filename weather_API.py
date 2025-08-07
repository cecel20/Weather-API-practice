 #pip install requests

import requests

url = f"http://api.openweathermap.org/data/2.5/weather?units=metric&lat=35.6762&lon=139.65&appid=058dfa52111b5a61524e13fc5609a30f"

try:
    response = requests.get(url)
except:
    print("No internet access: ()" )
response_json = response.json()


temp= response_json["main"]["temp"]
temp_min = response_json["main"]["temp_min"]
temp_max = response_json["main"]["temp_max"]

#print(f"In Tokyo it is currently {temp}° C")
#print(f"Today's High: {temp_max}° C")
#print(f"Today's Low: {temp_min}° C")

class City:
    def __init__(self, name, lat, lon, units = "metric"):
        self.name = name
        self.lat = lat
        self.lon = lon
        self.units = units
        self.get_data()
    def get_data(self):
        url = f"http://api.openweathermap.org/data/2.5/weather?units={self.units}&lat= {self.lat}&lon={self.lon}&appid=058dfa52111b5a61524e13fc5609a30f"

        try:
            response = requests.get(url)
        except:
            print("No internet access: ()" )
            #response_json = response.json()

        self.response_json = response_json
        #“Take this response dictionary I just got and store it as part of this object, 
        # so I can use it later with self.response_json.”


        self.temp= response_json["main"]["temp"]
        self.temp_min = response_json["main"]["temp_min"]
        self.temp_max = response_json["main"]["temp_max"]

    def temp_print(self):
        units_symbol = "C"
        print(f"In Tokyo it is currently {self.temp}° {units_symbol}")
        print(f"Today's High: {self.temp_max}° {units_symbol}")
        print(f"Today's Low: {self.temp_min}° {units_symbol}")

my_city = City("Tokyo", 35.6762, 139.6503) 
my_city.temp_print()

vacation_city = City("Portland", 45.5152, -122.6784, units = "imperial")
vacation_city.temp_print()
print(vacation_city.response_json)