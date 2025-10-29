
import re, pandas as pd
from data_loaders import load_rainfall, load_crop_production

STATE_LIST = ['andhra pradesh','arunachal pradesh','assam','bihar','chhattisgarh','goa','gujarat','haryana','himachal pradesh','jharkhand','karnataka','kerala','madhya pradesh','maharashtra','manipur','meghalaya','mizoram','nagaland','odisha','punjab','rajasthan','sikkim','tamil nadu','telangana','tripura','uttar pradesh','uttarakhand','west bengal','delhi','jammu and kashmir','ladakh']

def parse_question(q: str):
    ql = q.lower()
    states = [s for s in STATE_LIST if s in ql]
    years = 5
    m = re.search(r'last\s+(\d+)\s+years?', ql)
    if m: years = int(m.group(1))
    topm = 3
    m2 = re.search(r'top\s+(\d+)', ql); 
    if m2: topm = int(m2.group(1))

    crop_type = None
    for grp in ['cereals','pulses','oilseeds','millets','horticulture','sugarcane','rice','wheat']:
        if grp in ql:
            crop_type = grp; break

    specific_crop = None
    for c in ['rice','wheat','maize','sugarcane','cotton','paddy','millets','pulses']:
        if re.search(r'\b' + re.escape(c) + r'\b', ql):
            specific_crop = c; break

    return {'states': list(dict.fromkeys(states)), 'years': years, 'topm': topm, 'crop_type': crop_type, 'specific_crop': specific_crop}

def answer_compare_rainfall_and_top_crops(state_x, state_y, years, crop_type, topm):
    rx = load_rainfall(state_x, years)
    ry = load_rainfall(state_y, years)
    cx = load_crop_production(state_x, crop_type=crop_type, top_m=topm, level='state', years=years)
    cy = load_crop_production(state_y, crop_type=crop_type, top_m=topm, level='state', years=years)

    avg_rx = rx['rainfall_mm'].mean()
    avg_ry = ry['rainfall_mm'].mean()

    topx = (cx.groupby('crop')['production_tonnes'].sum().sort_values(ascending=False).head(topm)).reset_index()
    topy = (cy.groupby('crop')['production_tonnes'].sum().sort_values(ascending=False).head(topm)).reset_index()

    citations = [
        {'title': 'IMD Rainfall (via data.gov.in)', 'url': 'https://data.gov.in/'},
        {'title': 'Crop Production (MoA&FW via data.gov.in)', 'url': 'https://data.gov.in/'}
    ]

    return {'avg_rainfall': {state_x: round(avg_rx,2), state_y: round(avg_ry,2)},
            'top_crops': {state_x: topx, state_y: topy},
            'tables': {'rainfall_'+state_x: rx, 'rainfall_'+state_y: ry, 'crops_'+state_x: cx, 'crops_'+state_y: cy},
            'citations': citations}

def answer_highest_lowest_district(state_x, state_y, crop):
    cx = load_crop_production(state_x, level='district', years=1)
    cy = load_crop_production(state_y, level='district', years=1)
    cx = cx[cx['crop'].str.lower() == crop.lower()]
    cy = cy[cy['crop'].str.lower() == crop.lower()]
    latest_x = cx['year'].max(); latest_y = cy['year'].max()
    high_x = cx[cx['year']==latest_x].sort_values('production_tonnes', ascending=False).head(1)
    low_y  = cy[cy['year']==latest_y].sort_values('production_tonnes', ascending=True).head(1)

    citations = [{'title': 'Crop Production – District (MoA&FW via data.gov.in)', 'url': 'https://data.gov.in/'}]
    return {'latest_years': {state_x: int(latest_x), state_y: int(latest_y)},
            'highest_'+state_x: high_x, 'lowest_'+state_y: low_y,
            'citations': citations}
