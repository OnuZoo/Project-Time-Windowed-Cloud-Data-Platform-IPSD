import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Earthquake Data Platform", layout="wide")

# Kontrak data: nama kolom harus sama dengan DDL Supabase
EVENT_SQL = """
SELECT event_id, time_utc AS event_time, magnitude, depth_km, latitude, longitude, place,
       region, magnitude_category AS mag_category, depth_category, tsunami, alert, sig, event_type
FROM fact_earthquake
"""
RUN_SQL = """
SELECT run_id::text AS run_id, window_start_utc, window_end_utc, raw_count, clean_count,
       rejected_count, execution_duration_sec, status
FROM run_audit ORDER BY created_at DESC
"""


def db_url():
    try:
        return st.secrets["SUPABASE_DB_URL"]
    except (KeyError, FileNotFoundError):
        return None


@st.cache_data(ttl=600)
def query(sql):
    import psycopg2

    conn = psycopg2.connect(db_url(), connect_timeout=10)
    try:
        with conn.cursor() as cur:
            cur.execute(sql)
            cols = [c[0] for c in cur.description]
            return pd.DataFrame(cur.fetchall(), columns=cols)
    finally:
        conn.close()


@st.cache_data
def demo_events(n=400):
    rng = np.random.default_rng(42)
    mag = np.round(rng.uniform(2.5, 7.0, n), 1)
    depth = np.round(rng.gamma(1.2, 60, n).clip(1, 650), 1)
    return pd.DataFrame({
        "event_id": [f"demo{i:04d}" for i in range(n)],
        "event_time": pd.Timestamp("2026-12-01", tz="UTC")
        + pd.to_timedelta(rng.integers(0, 12 * 86400, n), unit="s"),
        "magnitude": mag,
        "depth_km": depth,
        "latitude": rng.uniform(-50, 60, n),
        "longitude": rng.uniform(-180, 180, n),
        "place": "Lokasi contoh",
        "region": rng.choice(["Indonesia", "Japan", "Chile", "Alaska"], n),
        "mag_category": np.select(
            [mag < 4, mag < 5, mag < 6], ["Minor", "Light", "Moderate"], "Strong"),
        "depth_category": np.select(
            [depth < 70, depth <= 300], ["Shallow", "Intermediate"], "Deep"),
        "tsunami": rng.choice([0, 1], n, p=[0.95, 0.05]),
        "alert": rng.choice(["none", "green", "yellow"], n, p=[0.85, 0.12, 0.03]),
        "sig": (mag * 80).astype(int),
        "event_type": "earthquake",
    })


is_demo = db_url() is None
try:
    df = demo_events() if is_demo else query(EVENT_SQL)
    runs = pd.DataFrame() if is_demo else query(RUN_SQL)
except Exception as e:
    st.error(f"Gagal membaca Supabase: {type(e).__name__}. Cek secrets dan nama tabel.")
    st.stop()

st.title("Time-Windowed Earthquake Dashboard")
if is_demo:
    st.warning("DATA CONTOH (acak). Belum terhubung ke Supabase.")
if df.empty:
    st.info("Tabel events masih kosong.")
    st.stop()

df["event_time"] = pd.to_datetime(df["event_time"], utc=True)
for col in ["magnitude", "depth_km", "latitude", "longitude"]:
    df[col] = df[col].astype(float)
df["alert"] = df["alert"].fillna("none")
df["region"] = df["region"].fillna("Unknown")

# ---------- Filter ----------
st.sidebar.header("Filter")
t_min = df["event_time"].min().floor("h").tz_localize(None).to_pydatetime()
t_max = df["event_time"].max().ceil("h").tz_localize(None).to_pydatetime()
if t_min == t_max:
    t_max += pd.Timedelta(hours=1)
start, end = st.sidebar.slider(
    "Waktu (UTC)", t_min, t_max, (t_min, t_max), format="DD/MM HH:mm")


def pick(label, col):
    options = sorted(df[col].dropna().unique())
    return st.sidebar.multiselect(label, options, placeholder="Semua")


def num_range(label, col):
    lo, hi = float(df[col].min()), float(df[col].max())
    if lo == hi:
        hi = lo + 0.1
    return st.sidebar.slider(label, lo, hi, (lo, hi))


mag_lo, mag_hi = num_range("Magnitudo", "magnitude")
dep_lo, dep_hi = num_range("Kedalaman (km)", "depth_km")
choices = {
    "region": pick("Negara / Wilayah", "region"),
    "mag_category": pick("Kategori magnitudo", "mag_category"),
    "depth_category": pick("Kategori kedalaman", "depth_category"),
    "tsunami": pick("Flag tsunami", "tsunami"),
    "alert": pick("Level alert", "alert"),
    "event_type": pick("Tipe event", "event_type"),
}

mask = (
    df["event_time"].between(pd.Timestamp(start, tz="UTC"), pd.Timestamp(end, tz="UTC"))
    & df["magnitude"].between(mag_lo, mag_hi)
    & df["depth_km"].between(dep_lo, dep_hi)
)
for col, values in choices.items():
    if values:
        mask &= df[col].isin(values)
view = df[mask]

# ---------- KPI ----------
k1, k2, k3, k4 = st.columns(4)
k1.metric("Event terfilter", f"{len(view):,}")
k2.metric("Total di database" if not is_demo else "Total contoh", f"{len(df):,}")
k3.metric("Magnitudo maks", f"{view['magnitude'].max():.1f}" if len(view) else "-")
k4.metric("Flag tsunami", int(view["tsunami"].sum()))

tab_chart, tab_map, tab_data, tab_runs = st.tabs(
    ["Grafik", "Peta", "Data Explorer", "Riwayat Run"])

with tab_chart:
    if view.empty:
        st.info("Tidak ada event untuk filter ini.")
    else:
        daily = view.set_index("event_time").resample("D").size().reset_index(name="jumlah")
        st.plotly_chart(px.line(daily, x="event_time", y="jumlah", title="Tren harian (UTC)"))
        hourly = view["event_time"].dt.hour.value_counts().sort_index().rename_axis("jam").reset_index(name="jumlah")
        st.plotly_chart(px.bar(hourly, x="jam", y="jumlah", title="Event per jam UTC"))
        a, b = st.columns(2)
        a.plotly_chart(px.histogram(view, x="magnitude", title="Distribusi magnitudo"))
        b.plotly_chart(px.histogram(view, x="depth_km", title="Distribusi kedalaman"))
        top = view["region"].value_counts().head(10).rename_axis("region").reset_index(name="jumlah")
        st.plotly_chart(px.bar(top, x="jumlah", y="region", orientation="h",
                               title="10 wilayah teratas (jumlah event)"))

with tab_map:
    fig = px.scatter_geo(view, lat="latitude", lon="longitude", color="depth_category",
                         hover_name="place", hover_data=["magnitude", "depth_km"],
                         projection="natural earth")
    st.plotly_chart(fig)

with tab_data:
    term = st.text_input("Cari lokasi atau event_id")
    table = view
    if term:
        hit = (view["place"].str.contains(term, case=False, na=False, regex=False)
               | view["event_id"].str.contains(term, case=False, na=False, regex=False))
        table = view[hit]
    st.dataframe(table.sort_values("event_time", ascending=False), hide_index=True)

with tab_runs:
    if runs.empty:
        st.info("Belum ada data run_audit.")
    else:
        st.dataframe(runs, hide_index=True)
