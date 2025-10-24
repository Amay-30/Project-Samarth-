import pandas as pd

class DataCleaner:
    @staticmethod
    def clean_agri_data(df):
        if not df.empty:
            df = df.rename(columns={
                'District_Name': 'district',
                'State_Name': 'state',
                'Crop': 'crop',
                'Season': 'season',
                'Area': 'area',
                'Production': 'production',
                'Year': 'year'
            }, errors='ignore')  # Use errors='ignore' to avoid KeyError
        return df

    @staticmethod
    def clean_climate_data(df):
        if not df.empty:
            df = df.rename(columns={
                'SUBDIVISION': 'subdivision',
                'YEAR': 'year',
                'ANNUAL': 'annual_rainfall'
            }, errors='ignore')  # Use errors='ignore' to avoid KeyError
        return df
