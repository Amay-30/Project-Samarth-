import requests
import pandas as pd
from io import StringIO

class APIHandler:
    def __init__(self, api_key=None):
        self.api_key = api_key
        self.base_url = "https://api.data.gov.in/resource/"

    def fetch_data(self, resource_id, filters=None, format='json'):
        url = f"{self.base_url}{resource_id}"
        headers = {'api-key': self.api_key} if self.api_key else {}
        params = {'format': format}
        if filters:
            params.update(filters)

        response = requests.get(url, headers=headers, params=params)

        if response.status_code == 200:
            if format == 'json':
                data = response.json()
                if 'records' in data:
                    return pd.DataFrame(data['records'])
            elif format == 'csv':
                return pd.read_csv(StringIO(response.text))
        else:
            print(f"Failed to fetch data: {response.status_code}")
            return pd.DataFrame()
        return pd.DataFrame()
