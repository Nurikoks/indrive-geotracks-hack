import numpy as np
import pandas as pd

def apply_privacy(df: pd.DataFrame, k: int = 10, add_noise: bool = True, noise_scale: float = 1.0) -> pd.DataFrame:
    d = df.copy()
    if add_noise:
        noise = np.random.laplace(loc=0.0, scale=noise_scale, size=len(d))
        d['rides_count'] = (d['rides_count'] + noise).clip(lower=0).round().astype(int)
    d = d[d['rides_count'] >= k]
    return d
