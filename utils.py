
import duckdb, time, hashlib, pandas as pd
from contextlib import contextmanager

CACHE_DB = 'cache.duckdb'

def _hash_key(obj: dict) -> str:
    import json
    blob = json.dumps(obj, sort_keys=True)
    return hashlib.sha1(blob.encode()).hexdigest()

def init_cache():
    con = duckdb.connect(CACHE_DB)
    con.execute('CREATE TABLE IF NOT EXISTS cache (key TEXT PRIMARY KEY, ts DOUBLE, payload BLOB)')
    con.close()

def cache_get(key_dict):
    k = _hash_key(key_dict)
    con = duckdb.connect(CACHE_DB)
    try:
        res = con.execute('SELECT payload FROM cache WHERE key=?', [k]).fetchone()
        return None if not res else res[0]
    finally:
        con.close()

def cache_put(key_dict, payload_df: pd.DataFrame):
    k = _hash_key(key_dict)
    con = duckdb.connect(CACHE_DB)
    try:
        con.execute('INSERT OR REPLACE INTO cache VALUES (?, ?, ?)', [k, time.time(), payload_df.to_parquet(index=False)])
    finally:
        con.close()
