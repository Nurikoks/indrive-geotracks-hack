import pandas as pd
import pydeck as pdk
import h3pandas

def hex_layer(df: pd.DataFrame):
    d = df.h3.h3_to_geo_boundary()
    return pdk.Layer('PolygonLayer', d, get_polygon='h3_poly', get_elevation='rides_count', get_fill_color='[rides_count, 128, 200]', extruded=True, pickable=True)
