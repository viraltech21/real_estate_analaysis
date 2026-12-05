import streamlit as st

st.set_page_config(
    page_title="Real Estate Analytics & Predictor",
    page_icon="🏠",
    layout="wide"
)

# Header section
st.title("🏠 Real Estate Analytics & Property Advisor")
st.markdown(
    "Explore property market trends, estimate fair apartment/house prices, "
    "and discover similar residential societies using machine learning."
)

st.divider()

# Three navigation cards matching your exact filenames in pages/
col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.subheader("💰 Price Predictor")
        st.write(
            "Predict property prices based on sector, area, bedrooms, "
            "balconies, age, and luxury amenities."
        )
        st.page_link(
            "pages/1_Price Predictor.py",
            label="Open Price Predictor",
            icon="➡️",
            use_container_width=True
        )

with col2:
    with st.container(border=True):
        st.subheader("📊 Analysis App")
        st.write(
            "Explore interactive maps, sector-wise price per sq. ft., "
            "BHK distributions, and feature wordclouds."
        )
        st.page_link(
            "pages/2_Analysis App.py",
            label="Explore Market Analysis",
            icon="➡️",
            use_container_width=True
        )

with col3:
    with st.container(border=True):
        st.subheader("🏢 Recommend Apartments")
        st.write(
            "Find similar apartments and societies based on location "
            "radius, price range, and facility similarity."
        )
        st.page_link(
            "pages/3_Recommend Appartments.py",
            label="Find Recommendations",
            icon="➡️",
            use_container_width=True
        )

st.divider()
st.caption("Built with Python, Scikit-Learn, Plotly, and Streamlit.")
