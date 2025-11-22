# SmartSegment – RFM Loyalty Dashboard

## The Problem
E-commerce businesses often struggle to identify which customers are about to churn. They treat all customers the same, sending generic marketing emails that result in low engagement and high unsubscribe rates. Without knowing who their "Champions" or "At Risk" customers are, they leave money on the table.

## The Solution
**SmartSegment** is an automated RFM (Recency, Frequency, Monetary) segmentation engine. It analyzes transaction data to group customers into actionable segments, allowing marketers to target the right people with the right message at the right time.

### Key Features
- **Automated Segmentation**: Instantly classifies customers into "Champions", "At Risk", "Loyalists", etc.
- **Revenue Impact Estimator**: Calculates the potential revenue loss from "At Risk" customers.
- **Visual Segment Map**: A scatter plot visualization to instantly understand the health of your customer base.
- **Actionable Insights**: Provides specific marketing strategies for each segment (e.g., "Send 10% discount to At Risk users").

## How to Run
1.  **Clone the repository**:
    ```bash
    git clone <repository_url>
    cd dashboard
    ```
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the app**:
    ```bash
    streamlit run app.py
    ```
4.  **Use the App**:
    - Click "Don't have data? Load Sample Dataset" to see a demo.
    - Or upload your own CSV with columns: `Order ID`, `Customer ID`, `Date`, `Amount`.

## Product Roadmap (Future)
- **Mailchimp Integration**: One-click export of segments to email marketing tools.
- **AI-Based Churn Prediction**: Use machine learning to predict *future* churn probability, not just historical behavior.
- **CLV Prediction**: Estimate the Customer Lifetime Value to optimize acquisition costs.
