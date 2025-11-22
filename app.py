import streamlit as st
import pandas as pd
import plotly.express as px
from rfm_logic import calculate_rfm, apply_segmentation, calculate_revenue_impact

# Page Config
st.set_page_config(page_title="SmartSegment - RFM Dashboard", layout="wide")

# Title and Intro
st.title("SmartSegment: RFM Loyalty Dashboard")
st.markdown("""
    **Identify your best customers and save the ones at risk.**
    This tool segments your customers based on Recency, Frequency, and Monetary (RFM) value.
""")

# Sidebar for Inputs
st.sidebar.header("Data Input")
uploaded_file = st.sidebar.file_uploader("Upload Transaction CSV", type=["csv"])
load_demo = st.sidebar.button("Don't have data? Load Sample Dataset")

data = None

# Load Data Logic
if load_demo:
    try:
        data = pd.read_csv("sample_data.csv")
        st.sidebar.success("Sample dataset loaded!")
    except FileNotFoundError:
        st.sidebar.error("Sample data file not found.")
elif uploaded_file is not None:
    try:
        data = pd.read_csv(uploaded_file)
        st.sidebar.success("File uploaded successfully!")
    except Exception as e:
        st.sidebar.error(f"Error reading file: {e}")

# Main App Logic
if data is not None:
    # Show raw data preview
    with st.expander("View Raw Data"):
        st.dataframe(data.head())

    # Calculate RFM
    try:
        rfm = calculate_rfm(data)
        rfm = apply_segmentation(rfm)
        
        # --- Metrics Section ---
        st.header("Key Metrics")
        col1, col2, col3, col4 = st.columns(4)
        
        total_customers = len(rfm)
        avg_order_value = rfm['Monetary'].mean()
        revenue_at_risk = calculate_revenue_impact(rfm)
        champions_count = len(rfm[rfm['Segment'] == 'Champions'])

        col1.metric("Total Customers", total_customers)
        col2.metric("Avg Customer Value", f"${avg_order_value:.2f}")
        col3.metric("Revenue at Risk", f"${revenue_at_risk:.2f}", delta_color="inverse")
        col4.metric("Champions", champions_count)
        
        st.markdown("---")

        # --- Visualizations ---
        st.header("Customer Segments")
        
        # 1. Segment Distribution (Bar Chart)
        segment_counts = rfm['Segment'].value_counts().reset_index()
        segment_counts.columns = ['Segment', 'Count']
        
        fig_bar = px.bar(segment_counts, x='Segment', y='Count', color='Segment', 
                         title="Customer Distribution by Segment",
                         text='Count')
        
        # 2. Segment Map (Scatter Plot)
        fig_scatter = px.scatter(rfm, x='Recency', y='Frequency', color='Segment',
                                 size='Monetary', hover_data=['Customer ID', 'Monetary'],
                                 title="Segment Map: Recency vs Frequency (Size = Monetary Value)")
        
        col_viz1, col_viz2 = st.columns(2)
        col_viz1.plotly_chart(fig_bar, use_container_width=True)
        col_viz2.plotly_chart(fig_scatter, use_container_width=True)

        # --- Actionable Insights ---
        st.header("Actionable Insights")
        
        selected_segment = st.selectbox("Select a Segment to View Actions", rfm['Segment'].unique())
        
        filtered_customers = rfm[rfm['Segment'] == selected_segment]
        st.write(f"Showing {len(filtered_customers)} customers in **{selected_segment}**")
        st.dataframe(filtered_customers)
        
        if selected_segment == 'At Risk':
            st.warning(f"⚠️ **Recommended Action for 'At Risk' Customers:**\n\nThese customers spent significantly in the past but haven't purchased recently.\n\n**Strategy:** Trigger a 'We Miss You' email campaign with a 10% discount code to reactivate them.")
            if st.button("Simulate Sending Email Campaign"):
                st.toast(f"Email campaign sent to {len(filtered_customers)} 'At Risk' customers!", icon="📧")
        
        elif selected_segment == 'Champions':
            st.success(f"🏆 **Recommended Action for 'Champions':**\n\nThese are your best customers.\n\n**Strategy:** Invite them to a VIP Loyalty Program or offer early access to new products.")
        
        elif selected_segment == 'Hibernating':
            st.info(f"💤 **Recommended Action for 'Hibernating':**\n\nThese customers have been inactive for a long time.\n\n**Strategy:** Send a survey to understand why they left, or a very aggressive 'Come Back' offer.")

    except KeyError as e:
        st.error(f"Data format error: Missing column {e}. Please ensure your CSV has 'Order ID', 'Customer ID', 'Date', and 'Amount'.")
    except Exception as e:
        st.error(f"An error occurred during analysis: {e}")

else:
    st.info("Please upload a CSV file or load the sample dataset to begin.")
