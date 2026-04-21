# Importing libraries
import json
import logging
import os
import requests
import pandas as pd
from dotenv import load_dotenv


load_dotenv() # loading environment variables from .env file

# Creating a directory for logs if it doesn't exist
if not os.path.exists('logs'):
    os.makedirs('logs')


log_path = 'logs/rick_and_morty_pipeline.log'

# setting up logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler(log_path, mode = 'w', encoding = 'utf-8')
file_handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))

logger.addHandler(file_handler)

# Function to fetch data from the API
def fetch_data(url: str) -> list:
    '''Fecthes data from the given URL and returns it as a list.'''
    try:
        page = 1
        all_data = []

        while True:
            response = requests.get(url, params={'page': page})
            data = response.json()
            all_data.extend(data['results'])

            if not data['info']['next']:
                break          
            page += 1
        logger.info(f'Successfully fetched data from {url}')
        print(f'Total characters fetched: {len(all_data)}')
        return all_data
    except Exception as e:
        logger.error(f'Error fetching data from {url}: {e}')
        print(f'Error fetching data from {url}: {e}')
        return []

# Function to clean and transform the data
def clean_data(data: list) -> pd.DataFrame:
    ''' Cleans and transforms the data into a pandas Dataframe.'''
    try:
        df = pd.DataFrame(data)
        logger.info('Data successfully transformed into DataFrame')
        # dropping unncessary columns
        keep_columns = ['id', 'name', 'status', 'species','gender', 'origin']
        df = df[keep_columns]
        logger.info(f'Columns kept: {keep_columns}')
        print(f'Columns after cleaning: {df.columns.tolist()}')

        # Extracting origin name from the nested dictionary
        df['origin'] = df['origin'].apply(lambda x: x['name'])
        logger.info('Origin column successfully extracted')
        print('Origin column successfully extracted')
        
        # Handling missing values
        df.fillna('Unknown', inplace = True)
        logger.info('Missing values filled with "Unknown"')
        print(f'Missing values after cleaning: {df.isnull().sum().sum()}')
        return df
    except Exception as e:
        logger.error(f'Error cleaning data: {e}')
        return pd.DataFrame() # Returnin an empty DataFrame in case of error
    
# Funtiction do save the cleaned data to a parquet file
def save_data(df: pd.DataFrame, file_path: str) -> None:
    '''Saves the cleaned Dataframe to a parquet file.'''
    try:
        df.to_parquet(file_path, index =False)
        logger.info(f'Data successfully saved to {file_path}')
        print(f'Data successfully saved to {file_path}')
    except Exception as e:
        logger.error(f'Error saving data to {file_path}: {e}')
        print(f'Error saving data to {file_path}: {e}')

# Maind function to orchestrate the pipeline
if __name__ == "__main__":
    data_raw = fetch_data(os.getenv('API_URL')) # Fetching data from the API
    json_path = 'data/rick_and_morty_raw.json'
    output_path = 'data/processed/rick_and_morty_characters.parquet'

    os.makedirs(os.path.dirname(json_path), exist_ok = True) # Creating directory for raw data if it doesn't exist
    os.makedirs(os.path.dirname(output_path), exist_ok = True) # Creating directory for processed data if it doesn't exist

    if data_raw:
        with open(json_path, 'w', encoding= 'utf-8') as f:
            json.dump(data_raw, f, ensure_ascii= False, indent= 2)
        logger.info(f'Raw data succesfully saved to {json_path}')
        print(f'Raw data succesfully saved to {json_path}')
    
    df_transformed = clean_data(data_raw) # Cleaning and transforming the data
    print(df_transformed.head())

    save_data(df_transformed, output_path) # Saving the cleaned data to a parquet file.

