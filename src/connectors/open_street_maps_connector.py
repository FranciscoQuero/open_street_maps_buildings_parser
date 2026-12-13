import requests


class OpenStreetMapConnector(object):
    MAP_URI = 'https://api.openstreetmap.org/api/0.6/map.json'
    # The OSM API usage policy requires an identifying User-Agent; anonymous requests may be blocked.
    HEADERS = {'User-Agent': 'open-street-maps-buildings-parser/1.1'}
    TIMEOUT_SECONDS = 60

    def __init__(self, boundaries):
        self._boundaries = boundaries

    def get_map_in_boundaries(self):
        boundaries_box = self._get_boundaries_box()
        payload = {'bbox': boundaries_box}
        map_file = requests.get(self.MAP_URI, params=payload, headers=self.HEADERS, timeout=self.TIMEOUT_SECONDS)
        # Fail loudly (e.g. 400 when the box exceeds the API area limit) instead of saving an error page as the map.
        map_file.raise_for_status()
        return map_file

    def _get_boundaries_box(self):
        boundaries_list = [self._boundaries.minimum_longitude, self._boundaries.minimum_latitude,
                           self._boundaries.maximum_longitude, self._boundaries.maximum_latitude]
        boundaries_list_string = [str(element) for element in boundaries_list]
        return ','.join(boundaries_list_string)
