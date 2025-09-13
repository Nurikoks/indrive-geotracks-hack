import pandas as pd

def baseline_yesterday_same_hour(df: pd.DataFrame) -> pd.DataFrame:
    d = df.copy()
    d['timestamp_hour'] = pd.to_datetime(d['timestamp_hour'])
    prev = d[['h3','timestamp_hour','rides_count']].copy()
    prev['timestamp_hour'] = prev['timestamp_hour'] + pd.Timedelta(hours=24)
    prev = prev.rename(columns={'rides_count':'y_pred_baseline'})
    out = pd.merge(d, prev, on=['h3','timestamp_hour'], how='left')
    return out
