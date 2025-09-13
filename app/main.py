import streamlit as st
import pandas as pd

st.set_page_config(page_title='inDrive Geotracks — Hotspots', layout='wide')
st.sidebar.title('Data & Settings')
uploaded = st.sidebar.file_uploader('Aggregates (parquet/csv)', type=['parquet','csv'])
k_anon = st.sidebar.number_input('k-anonymity threshold', min_value=1, value=10, step=1)
hour = st.sidebar.selectbox('Hour', list(range(0,24)), index=18)

@st.cache_data
def load_df(file):
    if file is None:
        return pd.DataFrame(columns=['h3','timestamp_hour','rides_count','avg_speed'])
    name = file.name if hasattr(file, 'name') else str(file)
    if name.endswith('.parquet'):
        return pd.read_parquet(file)
    return pd.read_csv(file)

df = load_df(uploaded)
st.title('Hotspot Overview')
if df.empty:
    st.info('Upload aggregated data with columns: h3, timestamp_hour, rides_count, avg_speed')
else:
    df['timestamp_hour'] = pd.to_datetime(df['timestamp_hour'])
    dd = df[df['timestamp_hour'].dt.hour == hour].copy()
    dd = dd[dd['rides_count'] >= k_anon]
    st.dataframe(dd.head(100))
