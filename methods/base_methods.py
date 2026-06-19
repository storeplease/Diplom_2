import requests

class BaseMethods:

    @staticmethod
    def _parse_response(response):
        try:
            return response.json()
        except requests.exceptions.JSONDecodeError:
            return response.text
    
    def _post(self, url, json=None, headers=None):
        response = requests.post(url, json=json, headers=headers, timeout=10)
        return self._parse_response(response), response.status_code

    def _get(self, url, headers=None):
        response = requests.get(url, headers=headers, timeout=10)
        return self._parse_response(response), response.status_code

    def _patch(self, url, json=None, headers=None):
        response = requests.patch(url, json=json, headers=headers, timeout=10)
        return self._parse_response(response), response.status_code

    def _delete(self, url, headers=None):
        response = requests.delete(url, headers=headers, timeout=10)
        return self._parse_response(response), response.status_code