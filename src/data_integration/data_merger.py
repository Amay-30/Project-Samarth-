import pandas as pd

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

class DataMerger:
    @staticmethod
    def merge_data(agri_df, climate_df):
        if agri_df.empty or climate_df.empty:
            print("One or both DataFrames are empty")  # Debug line
            return pd.DataFrame()

        print(f"Agri DataFrame before merge:\n{agri_df}")  # Debug line
        print(f"Climate DataFrame before merge:\n{climate_df}")  # Debug line

        # Merge DataFrames on 'state' and 'year'
        merged = pd.merge(agri_df, climate_df, on=['state', 'year'], how='inner')
        print(f"Merged DataFrame:\n{merged}")  # Debug line
        return merged
