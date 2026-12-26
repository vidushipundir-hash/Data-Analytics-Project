from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Restaurant Analytics Dashboard",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Reproducible synthetic demo data, based on the supplied Python project.
@st.cache_data
def create_data():
    rng = np.random.default_rng(42)
    restaurant_names = [
        "Spice Garden", "Urban Tadka", "Food Junction", "The Curry House",
        "Royal Biryani", "Cafe Aroma", "Green Leaf", "Taste of India",
        "Delhi Darbar", "Punjabi Rasoi", "The Food Factory", "Pizza Palace",
        "Burger Point", "South Spice", "Chai & Snacks", "Flavours",
        "Foodie Hub", "Masala Kitchen", "The Terrace", "Cafe Coffee Corner",
        "Biryani Blues", "Mughlai Treat", "Street Food Co", "Healthy Bites",
        "The Dining Room", "Grill House", "Tandoori Nights", "Café Delight",
        "Royal Kitchen", "Food Express", "The Hungry Fork", "Spice Route",
        "Dosa Plaza", "Kebab Nation", "The Breakfast Club", "Wok This Way",
        "Italiano", "Dessert House", "The Food Studio", "Garden Cafe",
        "Flame & Grill", "Curry Leaf", "The Snack Bar", "Metro Foods",
        "Taste Corner", "The Grand Kitchen", "Food Street", "The Food Lab",
        "Urban Eats", "Simply South"
    ]
    locations = [
        "Koramangala", "Indiranagar", "HSR Layout", "Whitefield",
        "Jayanagar", "Marathahalli", "BTM Layout", "JP Nagar",
        "MG Road", "Electronic City"
    ]
    restaurant_types = [
        "Casual Dining", "Cafe", "Quick Bites", "Fine Dining",
        "Bakery", "Dessert Parlour"
    ]
    cuisines = [
        "North Indian", "South Indian", "Chinese", "Italian",
        "Biryani", "Fast Food", "Mughlai", "Continental"
    ]
    n = len(restaurant_names)
    df = pd.DataFrame({
        "Restaurant Name": restaurant_names,
        "Location": rng.choice(locations, size=n),
        "Restaurant Type": rng.choice(
            restaurant_types, size=n,
            p=[0.25, 0.20, 0.25, 0.10, 0.10, 0.10]
        ),
        "Cuisine": rng.choice(cuisines, size=n),
        "Rating": np.round(rng.uniform(3.0, 4.9, n), 1),
        "Votes": rng.integers(50, 5000, n),
        "Cost for Two": rng.choice(
            [200, 250, 300, 350, 400, 500, 600, 700, 800, 1000, 1200, 1500],
            size=n
        ),
        "Online Order": rng.choice(["Yes", "No"], size=n, p=[0.70, 0.30]),
        "Table Booking": rng.choice(["Yes", "No"], size=n, p=[0.35, 0.65]),
    })
    df["Rating Category"] = pd.cut(
        df["Rating"], bins=[0, 3.5, 4.0, 4.5, 5.0],
        labels=["Average", "Good", "Very Good", "Excellent"]
    ).astype(str)
    df["Popularity Score"] = df["Rating"] * 20 + np.log1p(df["Votes"]) * 5
    df["Price Category"] = pd.cut(
        df["Cost for Two"], bins=[0, 300, 600, 1000, 2000],
        labels=["Budget", "Moderate", "Premium", "Luxury"]
    ).astype(str)
    return df

df = create_data()

# Styling
st.markdown("""
<style>
    .main {background-color: #f6f8fc;}
    .block-container {padding-top: 1.5rem; padding-bottom: 2rem;}
    [data-testid="stMetric"] {
        background: white; padding: 18px 20px; border-radius: 14px;
        border: 1px solid #e6eaf2; box-shadow: 0 2px 8px rgba(25,40,70,.04);
    }
    [data-testid="stSidebar"] {background-color: #111827;}
    [data-testid="stSidebar"] * {color: #f9fafb;}
    h1, h2, h3 {color: #172033;}
    .subtitle {color:#687386; margin-top:-10px;}
    .note {color:#687386; font-size:0.88rem;}
</style>
""", unsafe_allow_html=True)

st.title("🍽️ Restaurant Analytics")
st.markdown('<p class="subtitle">Explore restaurant ratings, pricing, cuisines and customer engagement.</p>', unsafe_allow_html=True)
st.info("Demo project: this dashboard uses reproducible synthetic sample data, not live restaurant listings.")

# Sidebar filters
st.sidebar.title("🎛️ Dashboard Controls")
st.sidebar.caption("Choose filters to update all charts and metrics.")
locations_selected = st.sidebar.multiselect(
    "Location", sorted(df["Location"].unique()), default=sorted(df["Location"].unique())
)
cuisines_selected = st.sidebar.multiselect(
    "Cuisine", sorted(df["Cuisine"].unique()), default=sorted(df["Cuisine"].unique())
)
types_selected = st.sidebar.multiselect(
    "Restaurant type", sorted(df["Restaurant Type"].unique()), default=sorted(df["Restaurant Type"].unique())
)
rating_range = st.sidebar.slider("Rating range", 3.0, 5.0, (3.0, 4.9), 0.1)
cost_range = st.sidebar.slider(
    "Cost for two (₹)", int(df["Cost for Two"].min()), int(df["Cost for Two"].max()),
    (int(df["Cost for Two"].min()), int(df["Cost for Two"].max())), step=50
)
online_selected = st.sidebar.selectbox("Online ordering", ["All", "Yes", "No"])
booking_selected = st.sidebar.selectbox("Table booking", ["All", "Yes", "No"])
search_text = st.sidebar.text_input("Search restaurant name", placeholder="Type a name…")

filtered = df[
    df["Location"].isin(locations_selected)
    & df["Cuisine"].isin(cuisines_selected)
    & df["Restaurant Type"].isin(types_selected)
    & df["Rating"].between(rating_range[0], rating_range[1])
    & df["Cost for Two"].between(cost_range[0], cost_range[1])
].copy()
if online_selected != "All":
    filtered = filtered[filtered["Online Order"] == online_selected]
if booking_selected != "All":
    filtered = filtered[filtered["Table Booking"] == booking_selected]
if search_text.strip():
    filtered = filtered[filtered["Restaurant Name"].str.contains(search_text.strip(), case=False, na=False)]

if st.sidebar.button("Reset filters", use_container_width=True):
    st.rerun()

# KPI row
total = len(filtered)
avg_rating = filtered["Rating"].mean() if total else 0
avg_cost = filtered["Cost for Two"].mean() if total else 0
votes = int(filtered["Votes"].sum()) if total else 0
online_pct = (filtered["Online Order"].eq("Yes").mean() * 100) if total else 0

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Restaurants", f"{total:,}", help="Number of restaurants matching the current filters")
k2.metric("Average rating", f"{avg_rating:.2f}/5" if total else "—")
k3.metric("Avg. cost for two", f"₹{avg_cost:,.0f}" if total else "—")
k4.metric("Customer votes", f"{votes:,}")
k5.metric("Online ordering", f"{online_pct:.1f}%" if total else "—")

st.divider()

if filtered.empty:
    st.warning("No restaurants match these filters. Widen the rating/cost range or select more categories.")
    st.stop()

# Tabs
tab_overview, tab_restaurants, tab_insights, tab_data = st.tabs(
    ["📊 Overview", "🏆 Restaurant Rankings", "💡 Insights", "📋 Data Explorer"]
)

template = "plotly_white"
with tab_overview:
    left, right = st.columns(2)
    with left:
        type_counts = filtered["Restaurant Type"].value_counts().rename_axis("Restaurant Type").reset_index(name="Restaurants")
        fig = px.bar(type_counts, x="Restaurants", y="Restaurant Type", orientation="h",
                     title="Restaurants by Type", color="Restaurants", template=template,
                     text="Restaurants", color_continuous_scale="Blues")
        fig.update_layout(coloraxis_showscale=False, yaxis={"categoryorder":"total ascending"})
        st.plotly_chart(fig, use_container_width=True)
    with right:
        fig = px.histogram(filtered, x="Rating", nbins=10, title="Rating Distribution",
                           template=template, color_discrete_sequence=["#6478e8"])
        if len(filtered):
            fig.add_vline(x=avg_rating, line_dash="dash", line_color="#e07a3f",
                          annotation_text=f"Mean {avg_rating:.2f}")
        fig.update_layout(bargap=0.12)
        st.plotly_chart(fig, use_container_width=True)

    left, right = st.columns(2)
    with left:
        loc = filtered.groupby("Location", as_index=False).agg(
            Restaurants=("Restaurant Name", "count"), Average_Rating=("Rating", "mean")
        ).sort_values("Restaurants", ascending=True)
        fig = px.bar(loc, x="Restaurants", y="Location", orientation="h",
                     title="Restaurants by Location", color="Average_Rating",
                     color_continuous_scale="Teal", template=template,
                     hover_data={"Average_Rating":":.2f"})
        st.plotly_chart(fig, use_container_width=True)
    with right:
        cuisine = filtered["Cuisine"].value_counts().reset_index()
        cuisine.columns = ["Cuisine", "Restaurants"]
        fig = px.pie(cuisine, names="Cuisine", values="Restaurants",
                     title="Cuisine Mix", hole=0.52, template=template)
        fig.update_traces(textposition="inside", textinfo="percent+label")
        st.plotly_chart(fig, use_container_width=True)

    fig = px.scatter(
        filtered, x="Cost for Two", y="Rating", size="Votes", color="Restaurant Type",
        hover_name="Restaurant Name", hover_data=["Cuisine", "Location", "Online Order"],
        title="Cost vs Rating (bubble size = customer votes)", template=template, size_max=34
    )
    st.plotly_chart(fig, use_container_width=True)

with tab_restaurants:
    st.subheader("Top 10 by rating")
    top_rating = filtered.sort_values(["Rating", "Votes"], ascending=[False, False]).head(10)
    fig = px.bar(top_rating.sort_values("Rating"), x="Rating", y="Restaurant Name",
                 orientation="h", color="Rating", color_continuous_scale="Viridis",
                 hover_data=["Location", "Cuisine", "Votes", "Cost for Two"],
                 title="Top restaurants by rating", template=template, range_x=[0, 5])
    fig.update_layout(coloraxis_showscale=False)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Most popular by calculated popularity score")
    popular = filtered.sort_values("Popularity Score", ascending=False).head(10)
    st.dataframe(
        popular[["Restaurant Name", "Location", "Cuisine", "Rating", "Votes", "Cost for Two", "Popularity Score"]],
        use_container_width=True, hide_index=True
    )

with tab_insights:
    highest = filtered.loc[filtered["Rating"].idxmax()]
    most_votes = filtered.loc[filtered["Votes"].idxmax()]
    expensive = filtered.loc[filtered["Cost for Two"].idxmax()]
    popular_type = filtered["Restaurant Type"].value_counts().idxmax()
    popular_location = filtered["Location"].value_counts().idxmax()
    popular_cuisine = filtered["Cuisine"].value_counts().idxmax()
    i1, i2 = st.columns(2)
    with i1:
        st.markdown("### Key findings")
        st.markdown(f"- **Highest-rated restaurant:** {highest['Restaurant Name']} ({highest['Rating']:.1f}/5)")
        st.markdown(f"- **Most votes:** {most_votes['Restaurant Name']} ({int(most_votes['Votes']):,} votes)")
        st.markdown(f"- **Highest cost for two:** {expensive['Restaurant Name']} (₹{int(expensive['Cost for Two']):,})")
        st.markdown(f"- **Most common restaurant type:** {popular_type}")
        st.markdown(f"- **Most common location:** {popular_location}")
        st.markdown(f"- **Most common cuisine:** {popular_cuisine}")
    with i2:
        st.markdown("### Quick interpretation")
        st.write(f"The current selection contains **{total} restaurants** with an average rating of **{avg_rating:.2f}/5**.")
        st.write(f"Average listed cost for two is **₹{avg_cost:,.0f}** and **{online_pct:.1f}%** offer online ordering.")
        st.write("These observations describe the filtered synthetic sample only; they should not be interpreted as market-wide facts.")
    category = filtered["Rating Category"].value_counts().reindex(
        ["Average", "Good", "Very Good", "Excellent"], fill_value=0
    ).reset_index()
    category.columns = ["Rating Category", "Restaurants"]
    fig = px.bar(category, x="Rating Category", y="Restaurants", color="Rating Category",
                 title="Rating Categories", template=template, text="Restaurants")
    st.plotly_chart(fig, use_container_width=True)

with tab_data:
    st.subheader("Restaurant records")
    st.caption(f"Showing {len(filtered)} matching records. Use the sidebar to filter the dataset.")
    display_cols = [
        "Restaurant Name", "Location", "Restaurant Type", "Cuisine", "Rating",
        "Rating Category", "Votes", "Cost for Two", "Price Category",
        "Online Order", "Table Booking", "Popularity Score"
    ]
    st.dataframe(
        filtered[display_cols].sort_values("Rating", ascending=False),
        use_container_width=True, hide_index=True
    )
    csv = filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Download filtered data (CSV)", data=csv,
        file_name="restaurant_analytics_filtered.csv", mime="text/csv",
        use_container_width=False
    )

st.divider()
st.markdown(
    '<p class="note">Built with Python, Pandas, Streamlit and Plotly · Synthetic sample data generated with a fixed random seed.</p>',
    unsafe_allow_html=True
)
