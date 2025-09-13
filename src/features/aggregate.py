import pandas as pd
import h3

def aggregate_trips_to_h3(df: pd.DataFrame, resolution: int = 8) -> pd.DataFrame:
    """Expect columns: trip_id, ts_start, lat, lon, speed(optional)
    Return columns: h3, timestamp_hour, rides_count, avg_speed
    """
    d = df.copy()
    d['timestamp_hour'] = pd.to_datetime(d['ts_start']).dt.floor('H')
    d['h3'] = [h3.geo_to_h3(lat, lon, resolution) for lat, lon in zip(d['lat'], d['lon'])]
    out = (d.groupby(['h3','timestamp_hour'])
             .agg(rides_count=('trip_id','nunique'), avg_speed=('speed','mean'))
             .reset_index())
    return out
