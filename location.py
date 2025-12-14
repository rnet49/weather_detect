import geocoder


def get_current_location():
    g = geocoder.ip("me")

    if not g.ok or not g.latlng:
        raise Exception("Не удалось определить местоположение")

    city = g.city or "Unknown"
    lat, lon = g.latlng
    return city, lat, lon
