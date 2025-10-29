
import os, requests, pandas as pd, io
from dotenv import load_dotenv
from utils import cache_get, cache_put

load_dotenv()
API_KEY = os.getenv('DATA_GOV_IN_API_KEY', '').strip()

SAMPLE_RAINFALL = 'data/sample_rainfall.csv'
SAMPLE_CROPS = 'data/sample_crops.csv'

def _get_json(url, params):
    r = requests.get(url, params=params, timeout=30)
    r.raise_for_status()
    return r.json()

def load_rainfall(state: str, years: int = 5):
    key = {'fn': 'rainfall', 'state': state.title(), 'years': years}
    cached = cache_get(key)
    if cached is not None:
        return pd.read_parquet(io.BytesIO(cached))

    if API_KEY:
        # TODO: Replace with actual resource_id & parsing
        df = pd.read_csv(SAMPLE_RAINFALL)
    else:
        df = pd.read_csv(SAMPLE_RAINFALL)

    df = df[df['state'].str.lower() == state.lower()].sort_values('year').tail(years)
    cache_put(key, df)
    return df.reset_index(drop=True)

def load_crop_production(geo: str, crop_type: str = None, top_m: int = 3, level: str = 'state', years: int = 5):
    key = {'fn': 'crops', 'geo': geo.title(), 'crop_type': (crop_type or '').title(), 'top_m': top_m, 'level': level, 'years': years}
    cached = cache_get(key)
    if cached is not None:
        return pd.read_parquet(io.BytesIO(cached))

    if API_KEY:
        # TODO: Replace with actual resource_id & parsing
        df = pd.read_csv(SAMPLE_CROPS)
    else:
        df = pd.read_csv(SAMPLE_CROPS)

    if level == 'state':
        df = df[df['state'].str.lower().isin([g.strip().lower() for g in geo.split(',')])]
    else:
        df = df[df['district'].str.lower().str.contains(geo.lower())]

    if crop_type:
        df = df[df['crop_group'].str.lower() == crop_type.lower()]

    df = df.sort_values(['state', 'year']).groupby('state').tail(years)
    cache_put(key, df)
    return df.reset_index(drop=True)
