import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

df = pd.read_csv("/home/claude/retail-dashboard/clean_sales_data.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

monthly = df.groupby(pd.Grouper(key="order_date", freq="MS"))["revenue"].sum().reset_index()
by_cat = df.groupby("category")["revenue"].sum().sort_values(ascending=False).reset_index()
by_region = df.groupby("region")["revenue"].sum().sort_values(ascending=False).reset_index()
quarterly = df.groupby(["year", "quarter"])["revenue"].sum().reset_index()
quarterly["label"] = quarterly["year"].astype(str) + " Q" + quarterly["quarter"].astype(str)

fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=("Monthly Revenue Trend (2022–2024)", "Revenue by Category",
                     "Revenue by Region", "Revenue by Quarter"),
    specs=[[{"colspan": 2}, None], [{"type": "bar"}, {"type": "bar"}]],
    row_heights=[0.45, 0.55], vertical_spacing=0.14
)

fig.add_trace(go.Scatter(x=monthly["order_date"], y=monthly["revenue"],
                          mode="lines+markers", line=dict(color="#1F3864", width=2),
                          name="Monthly Revenue"), row=1, col=1)

fig.add_trace(go.Bar(x=by_cat["category"], y=by_cat["revenue"],
                      marker_color="#2E75B6", name="By Category"), row=2, col=1)

fig.add_trace(go.Bar(x=by_region["region"], y=by_region["revenue"],
                      marker_color="#70AD47", name="By Region"), row=2, col=2)

fig.update_layout(
    title_text="Retail Sales Performance Dashboard (2022–2024)",
    title_font=dict(size=22, color="#1F3864"),
    height=750, width=1100, showlegend=False,
    template="plotly_white",
)
fig.update_yaxes(title_text="Revenue ($)", row=1, col=1)
fig.update_yaxes(title_text="Revenue ($)", row=2, col=1)
fig.update_yaxes(title_text="Revenue ($)", row=2, col=2)

fig.write_html("/home/claude/retail-dashboard/dashboard.html", include_plotlyjs="cdn")
print("Saved dashboard.html")
