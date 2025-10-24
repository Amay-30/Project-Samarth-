        
import pandas as pd
from .api_handler import APIHandler

class DataFetcher:
    subdivision_to_state = {
        'Andaman & Nicobar Islands': 'Andaman & Nicobar Islands',
        'Arunachal Pradesh': 'Arunachal Pradesh',
        'Assam & Meghalaya': ['Assam', 'Meghalaya'],
        'Bihar': 'Bihar',
        'Chhattisgarh': 'Chhattisgarh',
        'Coastal Andhra Pradesh': 'Andhra Pradesh',
        'Coastal Karnataka': 'Karnataka',
        'East Madhya Pradesh': 'Madhya Pradesh',
        'East Rajasthan': 'Rajasthan',
        'East Uttar Pradesh': 'Uttar Pradesh',
        'Gangetic West Bengal': 'West Bengal',
        'Gujarat Region': 'Gujarat',
        'Haryana': 'Haryana',
        'Himachal Pradesh': 'Himachal Pradesh',
        'Jammu & Kashmir': 'Jammu & Kashmir',
        'Jharkhand': 'Jharkhand',
        'Kerala': 'Kerala',
        'Konkan & Goa': ['Maharashtra', 'Goa'],
        'Madhya Maharashtra': 'Maharashtra',
        'Marathwada': 'Maharashtra',
        'Met Subdivision': 'Delhi',
        'Nagaland, Manipur, Mizoram & Tripura': ['Nagaland', 'Manipur', 'Mizoram', 'Tripura'],
        'North Interior Karnataka': 'Karnataka',
        'Odisha': 'Odisha',
        'Punjab': 'Punjab',
        'Rayalaseema': 'Andhra Pradesh',
        'Saurashtra & Kutch': 'Gujarat',
        'South Interior Karnataka': 'Karnataka',
        'Tamil Nadu & Pondicherry': ['Tamil Nadu', 'Puducherry'],
        'Telangana': 'Telangana',
        'Uttarakhand': 'Uttarakhand',
        'Vidarbha': 'Maharashtra',
        'West Madhya Pradesh': 'Madhya Pradesh',
        'West Rajasthan': 'Rajasthan',
        'West Uttar Pradesh': 'Uttar Pradesh'
    }

    def __init__(self, api_key=None):
        self.api_handler = APIHandler(api_key)
        self.crop_resource_id = "/resource/35be999b-0208-4354-b557-f6ca9a5355de"  # Replace with actual resource ID
        self.rainfall_resource_id = "/resource/8e0bd482-4aba-4d99-9cb9-ff124f6f1c2f"  # Replace with actual resource ID

    def fetch_agri_data(self, filters=None):
        filters = filters or {}
        # Load mock data for demonstration with correct column names
        data = {
            "District_Name": ["Pune", "Bangalore", "Nashik", "Amritsar", "Lucknow"],
            "State_Name": ["Maharashtra", "Karnataka", "Maharashtra", "Punjab", "Uttar Pradesh"],
            "Crop": ["Wheat", "Rice", "Wheat", "Rice", "Wheat"],
            "Season": ["Kharif", "Rabi", "Kharif", "Kharif", "Rabi"],
            "Area": [100, 150, 90, 200, 120],
            "Production": [1000, 1500, 800, 2000, 1200],
            "Year": [2020, 2020, 2021, 2021, 2020]
        }
        df = pd.DataFrame(data)

        # Apply filters if any
        if filters.get("state"):
            df = df[df["State_Name"].isin(filters["state"])]
        if filters.get("crop"):
            df = df[df["Crop"].isin(filters["crop"])]
        if filters.get("year"):
            df = df[df["Year"].isin([int(year) for year in filters["year"]])]

        print(f"Fetched agri data:\n{df}")  # Debug line
        if not df.empty:
            df = df.rename(columns={
                'District_Name': 'district',
                'State_Name': 'state',
                'Crop': 'crop',
                'Season': 'season',
                'Area': 'area',
                'Production': 'production',
                'Year': 'year'
            }, errors='ignore')
        return df

    def fetch_climate_data(self, filters=None):
        filters = filters or {}
        # Load mock data for demonstration with correct column names
        data = {
            "SUBDIVISION": ["Konkan & Goa", "Coastal Karnataka", "Madhya Maharashtra", "Punjab", "East Uttar Pradesh"],
            "YEAR": [2020, 2020, 2021, 2021, 2020],
            "ANNUAL": [500, 700, 450, 600, 800]
        }
        df = pd.DataFrame(data)

        # Apply filters if any
        if filters.get("state"):
            states = filters["state"]
            subdivisions = []
            for state in states:
                for subdivision, mapped_states in self.subdivision_to_state.items():
                    if state in (mapped_states if isinstance(mapped_states, list) else [mapped_states]):
                        subdivisions.append(subdivision)
            df = df[df["SUBDIVISION"].isin(subdivisions)]
        if filters.get("year"):
            df = df[df["YEAR"].isin([int(year) for year in filters["year"]])]

        print(f"Fetched climate data:\n{df}")  # Debug line
        if not df.empty:
            df = df.rename(columns={
                'SUBDIVISION': 'subdivision',
                'YEAR': 'year',
                'ANNUAL': 'annual_rainfall'
            }, errors='ignore')

            # Add a 'state' column to climate_df by mapping subdivisions
            df['state'] = df['subdivision'].map({
                subdivision: state
                for subdivision, state in self.subdivision_to_state.items()
                if isinstance(state, str)
            })

            # Handle subdivisions that map to multiple states
            for subdivision, states in self.subdivision_to_state.items():
                if isinstance(states, list):
                    for state in states:
                        mask = df['subdivision'] == subdivision
                        df.loc[mask, 'state'] = state

        return df
