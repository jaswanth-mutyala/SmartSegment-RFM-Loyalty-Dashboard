import pandas as pd
import datetime as dt

def calculate_rfm(df):
    """
    Calculates Recency, Frequency, and Monetary values from the dataframe.
    Assumes columns: 'Order ID', 'Customer ID', 'Date', 'Amount'
    """
    # Ensure Date is datetime
    df['Date'] = pd.to_datetime(df['Date'])
    
    # Reference date (simulate "today" as the day after the last purchase in the dataset for consistency)
    # In a real app, this might be dt.datetime.now(), but for static data, max date + 1 day is safer.
    reference_date = df['Date'].max() + dt.timedelta(days=1)
    
    # Group by Customer ID
    rfm = df.groupby('Customer ID').agg({
        'Date': lambda x: (reference_date - x.max()).days, # Recency
        'Order ID': 'count', # Frequency
        'Amount': 'sum' # Monetary
    }).reset_index()
    
    # Rename columns
    rfm.rename(columns={
        'Date': 'Recency',
        'Order ID': 'Frequency',
        'Amount': 'Monetary'
    }, inplace=True)
    
    return rfm

def segment_customer(row):
    """
    Simple rule-based segmentation.
    """
    if row['Recency'] < 30 and row['Frequency'] >= 3 and row['Monetary'] > 300:
        return 'Champions'
    elif row['Recency'] > 90 and row['Monetary'] > 200:
        return 'At Risk'
    elif row['Recency'] > 180:
        return 'Hibernating'
    elif row['Recency'] < 30:
        return 'Recent Users'
    elif row['Frequency'] >= 3:
        return 'Loyal Customers'
    else:
        return 'Potential Loyalists'

def apply_segmentation(rfm_df):
    """
    Applies segmentation logic to the RFM dataframe.
    """
    rfm_df['Segment'] = rfm_df.apply(segment_customer, axis=1)
    return rfm_df

def calculate_revenue_impact(rfm_df):
    """
    Calculates the total monetary value of 'At Risk' customers.
    """
    at_risk = rfm_df[rfm_df['Segment'] == 'At Risk']
    return at_risk['Monetary'].sum()
