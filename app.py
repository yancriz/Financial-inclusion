import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page Configuration
st.set_page_config(page_title="India DBT Dashboard", layout="wide")

# 2. Title & Header
st.title("🇮🇳 DBT State Performance Dashboard")
st.markdown("### Analyzing and Predicting State Rankings & Scores")
st.info("This dashboard uses government DBT data to analyze state-level fund transfer efficiency.")

# 3. Load & Process Data
@st.cache_data 
def load_data():
    # MAKE SURE THIS FILENAME MATCHES YOUR FILE EXACTLY
    file_name = 'DBT State Wise_Sample_Data.csv' 
    df = pd.read_csv('DBT State Wise_Sample_Data.csv')
    
    
    # FIX: Create the 'year' column that was missing
    df['year'] = df['Financial Year (fy)'].apply(lambda x: int(str(x).split('-')[0]))
    
    # Cleaning: Remove rows with empty values in important columns
    df = df.dropna(subset=['Total Amount of DBT Transfer (total_dbt_transfer)', 
                           'Total Number of DBT Transactions (no_of_dbt_transactions)'])
    return df

try:
    df = load_data()

    # 4. Sidebar Filters
    st.sidebar.header("Filter Data")
    # Now df['year'] exists because we created it in load_data()
    year_list = sorted(df['year'].unique(), reverse=True)
    selected_year = st.sidebar.selectbox("Select Financial Year", year_list)

    # Filtered Data
    filtered_df = df[df['year'] == selected_year]

    # 5. Key Metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        avg_score = filtered_df['Score (state_score)'].mean()
        st.metric("Avg State Score", f"{avg_score:.2f}")
    with col2:
        total_amt = filtered_df['Total Amount of DBT Transfer (total_dbt_transfer)'].sum()
        # Convert to Crores for better readability
        st.metric("Total Transfer (₹ Cr)", f"{total_amt/1e7:,.2f}")
    with col3:
        total_trans = filtered_df['Total Number of DBT Transactions (no_of_dbt_transactions)'].sum()
        st.metric("Total Transactions", f"{total_trans:,.0f}")

    # 6. Interactive Visualization
    st.subheader(f"Rankings for the Year {selected_year}")
    fig = px.bar(
        filtered_df.sort_values('Rank (rank)'), 
        x='State Name (state_name)', 
        y='Score (state_score)',
        color='Score (state_score)',
        color_continuous_scale='Viridis',
        hover_data=['Rank (rank)']
    )
    st.plotly_chart(fig, use_container_width=True)

    # 7. Data Preview
    if st.checkbox("Show Raw Data"):
        st.write(filtered_df)

except FileNotFoundError:
    st.error("Error: The CSV file was not found. Please ensure 'DBT State Wise_Sample_Data.csv' is in the same folder as this script.")
except Exception as e:
    st.error(f"An unexpected error occurred: {e}")
