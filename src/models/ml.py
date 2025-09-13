import pandas as pd
from sklearn.ensemble import RandomForestRegressor

def train_simple_regressor(train_df: pd.DataFrame, target_col: str = 'rides_count'):
    feat_cols = [c for c in train_df.columns if c not in {'h3','timestamp_hour',target_col}]
    X = train_df[feat_cols].fillna(0)
    y = train_df[target_col]
    model = RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1)
    model.fit(X, y)
    return model, feat_cols
