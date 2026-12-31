import pandas as pd
import streamlit as st

DATA_FILE = "data.csv"
REQUIRED = [
    "job_id", "date", "pages", "copies", "colour",
    "binding", "actual_minutes", "status"
]

st.set_page_config(page_title="PrintFlow", page_icon="🖨️", layout="centered")
st.title("PrintFlow")
st.caption("A local print-job duration estimator using the shop's own records.")

@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)

try:
    raw = load_data()
except FileNotFoundError:
    st.error("data.csv was not found. Put it in the same folder as app.py.")
    st.stop()
except Exception as exc:
    st.error(f"Could not read data.csv: {exc}")
    st.stop()

missing = [col for col in REQUIRED if col not in raw.columns]
if missing:
    st.error("CSV is missing required columns: " + ", ".join(missing))
    st.stop()

df = raw.copy()
df["pages"] = pd.to_numeric(df["pages"], errors="coerce")
df["copies"] = pd.to_numeric(df["copies"], errors="coerce")
df["actual_minutes"] = pd.to_numeric(df["actual_minutes"], errors="coerce")
df["colour"] = df["colour"].astype(str).str.strip().str.lower()
df["binding"] = df["binding"].astype(str).str.strip().str.lower()
df["status"] = df["status"].astype(str).str.strip().str.lower()

valid_base = (
    df["pages"].gt(0) & df["copies"].gt(0) &
    df["colour"].isin(["bw", "colour"]) &
    df["binding"].isin(["none", "staple", "spiral"]) &
    df["status"].isin(["completed", "pending"])
)
completed = df[valid_base & df["status"].eq("completed") &
               df["actual_minutes"].gt(0)].copy()
pending = df[valid_base & df["status"].eq("pending")].copy()
invalid_count = len(df) - int(valid_base.sum())

if invalid_count:
    st.warning(f"{invalid_count} row(s) have invalid basic fields and will be ignored.")
if len(completed) < 5:
    st.error(
        f"Only {len(completed)} valid completed jobs found. "
        "Collect more genuine completed-job records before using the estimator."
    )
    st.stop()

completed["units"] = completed["pages"] * completed["copies"]
completed["minutes_per_unit"] = completed["actual_minutes"] / completed["units"]

overall_rate = float(completed["minutes_per_unit"].median())
group_rates = (
    completed.groupby(["colour", "binding"])["minutes_per_unit"]
    .median()
    .to_dict()
)

def get_rate(colour, binding):
    # Use a matching historical group when it has at least 3 observations.
    group = completed[
        completed["colour"].eq(colour) & completed["binding"].eq(binding)
    ]
    if len(group) >= 3:
        return float(group["minutes_per_unit"].median()), "matching job group"
    return overall_rate, "overall historical median (small matching group)"

def estimate(pages, copies, colour, binding):
    rate, basis = get_rate(colour, binding)
    return max(1, round(pages * copies * rate)), basis

st.subheader("Shop data overview")
c1, c2, c3 = st.columns(3)
c1.metric("Valid completed jobs", len(completed))
c2.metric("Pending jobs", len(pending))
c3.metric("Median minutes per printed unit", f"{overall_rate:.3f}")

st.caption(
    "The estimate is based on the median time per page-copy unit. "
    "It is a rough planning aid, not a guaranteed delivery promise."
)

st.subheader("Estimate a new order")
with st.form("new_job"):
    pages = st.number_input("Number of pages", min_value=1, max_value=10000, value=10)
    copies = st.number_input("Number of copies", min_value=1, max_value=1000, value=1)
    colour = st.selectbox("Print type", ["bw", "colour"])
    binding = st.selectbox("Binding", ["none", "staple", "spiral"])
    submitted = st.form_submit_button("Estimate completion time")

if submitted:
    minutes, basis = estimate(int(pages), int(copies), colour, binding)
    queue_minutes = 0
    for _, job in pending.iterrows():
        job_minutes, _ = estimate(
            int(job["pages"]), int(job["copies"]),
            job["colour"], job["binding"]
        )
        queue_minutes += job_minutes

    st.success(f"Estimated processing time for this order: about {minutes} minutes.")
    st.info(f"Calculation basis: {basis}.")
    st.metric("Approximate time including currently pending jobs",
              f"{queue_minutes + minutes} minutes")

st.subheader("Data quality")
st.write(f"Rows read: {len(df)}")
st.write(f"Valid completed rows used for learning: {len(completed)}")
st.write(f"Pending rows included in queue estimate: {len(pending)}")
st.write(f"Rows ignored due to invalid basic fields: {invalid_count}")

with st.expander("View imported records"):
    st.dataframe(df, use_container_width=True)

st.caption(
    "Limitations: estimates depend on the quality and variety of recorded jobs. "
    "Machine faults, staff availability, interruptions, finishing complexity "
    "and unusually urgent work are not modelled."
)
