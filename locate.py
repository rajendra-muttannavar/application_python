from geopy.geocoders import Nominatim
geolocator = Nominatim(user_agent="groapi")
location = geolocator.reverse("12.97, 77.59")
print(location.address)