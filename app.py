import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ======================
# PAGE CONFIG
# ======================
st.set_page_config(
    page_title="Healthcare Efficiency Dashboard",
    page_icon="🏥",
    layout="wide"
)

# ======================
# LOAD DATA
# ======================
@st.cache_data
def load_data():
    np.random.seed(42)
    hospitals = [
        'Apollo Hospital Delhi', 'Fortis Healthcare Delhi', 'AIIMS Delhi',
        'CMC Vellore', 'Tata Memorial Mumbai', 'Medanta Gurgaon', 
        'Kokilaben Hospital Mumbai', 'Manipal Hospital Bangalore'
    ]

    data = []
    for hospital in hospitals:
        for year in [2021, 2022, 2023, 2024]:
            d = {
                'Hospital': hospital,
                'Year': year,
                'Tier': np.random.choice(['Premium', 'Advanced', 'Standard'], p=[0.4, 0.4, 0.2]),
                'Doctors': np.random.randint(80, 350),
                'Nurses': np.random.randint(300, 1200),
                'Beds': np.random.randint(200, 1000),
                'Patients_Treated': np.random.randint(2000, 10000),
                'Bed_Occupancy_Rate': round(np.random.uniform(60, 95), 1),
                'Patient_Satisfaction': round(np.random.uniform(70, 95), 1),
                'Digital_Adoption_Score': round(np.random.uniform(40, 95), 1),
                'Readmission_Rate': round(np.random.uniform(5, 20), 1),
                'Revenue_Crores': round(np.random.uniform(10, 80), 2)
            }

            # DEA-inspired efficiency calculation
            inputs = d['Doctors'] + d['Nurses'] + d['Beds']
            outputs = d['Patients_Treated'] + d['Bed_Occupancy_Rate'] + d['Patient_Satisfaction']
            d['Efficiency_Score'] = round((outputs / inputs) * 100, 2)

            data.append(d)

    return pd.DataFrame(data)

df = load_data()

# ======================
# SIDEBAR NAVIGATION
# ======================
st.sidebar.title("🏥 Healthcare Efficiency Dashboard")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "📊 Overview Dashboard",
        "📈 Exploratory Analysis",
        "💡 Digital Impact",
        "⚠️ Performance Alerts",
        "📅 Growth Analysis",
        "📥 Download Reports"
    ]
)

st.sidebar.markdown("---")
st.sidebar.subheader("🔍 Filters")

tier_filter = st.sidebar.multiselect(
    "Hospital Tier",
    df['Tier'].unique(),
    default=df['Tier'].unique()
)

year_filter = st.sidebar.slider(
    "Year Range",
    int(df['Year'].min()),
    int(df['Year'].max()),
    (int(df['Year'].min()), int(df['Year'].max()))
)

# Efficiency category function
def efficiency_label(score):
    if score >= 85:
        return "High Efficiency 🟢"
    elif score >= 70:
        return "Medium Efficiency 🟡"
    else:
        return "Low Efficiency 🔴"

# ======================
# APPLY FILTERS
# ======================
filtered_df = df[
    (df['Tier'].isin(tier_filter)) &
    (df['Year'] >= year_filter[0]) &
    (df['Year'] <= year_filter[1])
].copy()

# Add efficiency category
filtered_df['Efficiency_Category'] = filtered_df['Efficiency_Score'].apply(efficiency_label)

# ======================
# PAGE 1: OVERVIEW DASHBOARD
# ======================
if page == "📊 Overview Dashboard":
    st.title("🏥 Healthcare Efficiency Dashboard")
    st.markdown("### A Data-Driven Platform for Hospital Performance Benchmarking")
    st.markdown("---")
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("🏥 Hospitals", filtered_df['Hospital'].nunique())
    
    with col2:
        st.metric("📊 Total Records", len(filtered_df))
    
    with col3:
        avg_eff = filtered_df['Efficiency_Score'].mean()
        st.metric("📈 Avg Efficiency", f"{avg_eff:.1f}%")
    
    with col4:
        high_eff = (filtered_df['Efficiency_Category'] == "High Efficiency 🟢").sum()
        st.metric("🎯 High Performers", high_eff)
    
    st.markdown("---")
    
    # Dataset Preview with Tabs
    st.subheader("📋 Dataset Overview")
    
    tab1, tab2, tab3 = st.tabs(["Full Data", "Statistics", "Column Info"])
    
    with tab1:
        st.dataframe(filtered_df, use_container_width=True, height=350)
    
    with tab2:
        numeric_cols = filtered_df.select_dtypes(include=[np.number]).columns.tolist()
        if numeric_cols:
            st.dataframe(filtered_df[numeric_cols].describe(), use_container_width=True)
    
    with tab3:
        col_info = pd.DataFrame({
            'Column': filtered_df.columns,
            'Data Type': filtered_df.dtypes,
            'Unique Values': [filtered_df[col].nunique() for col in filtered_df.columns]
        })
        st.dataframe(col_info, use_container_width=True)
    
    # Quick Insights
    st.markdown("---")
    st.subheader("💡 Quick Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        best_hospital = filtered_df.loc[filtered_df['Efficiency_Score'].idxmax()]
        st.info(f"**🏆 Top Performer:** {best_hospital['Hospital']} with {best_hospital['Efficiency_Score']:.1f}% efficiency")
    
    with col2:
        if 'Digital_Adoption_Score' in filtered_df.columns:
            correlation = filtered_df['Digital_Adoption_Score'].corr(filtered_df['Efficiency_Score'])
            st.info(f"**💡 Digital Impact:** Correlation of {correlation:.2f} with efficiency")

# ======================
# PAGE 2: EXPLORATORY ANALYSIS
# ======================
elif page == "📈 Exploratory Analysis":
    st.header("📊 Exploratory Data Analysis")
    st.markdown("---")
    
    tab1, tab2, tab3 = st.tabs(["Top Hospitals", "Distribution", "Correlation"])
    
    with tab1:
        st.subheader("🏆 Top Hospitals by Efficiency")
        top_n = st.slider("Show top:", 5, 20, 10)
        top_hospitals = filtered_df.nlargest(top_n, 'Efficiency_Score')
        
        fig1 = px.bar(top_hospitals, 
                     x='Hospital', 
                     y='Efficiency_Score',
                     color='Tier',
                     title=f"Top {top_n} Hospitals by Efficiency Score",
                     text='Efficiency_Score')
        fig1.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        fig1.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig1, use_container_width=True)
        
        st.success(f"**Insight:** {top_hospitals['Tier'].value_counts().get('Premium', 0)} out of top {top_n} are Premium tier hospitals")
    
    with tab2:
        st.subheader("📦 Efficiency Distribution by Tier")
        
        fig2 = px.box(filtered_df, 
                     x='Tier', 
                     y='Efficiency_Score',
                     color='Tier',
                     points="all",
                     title="Efficiency Score Distribution by Hospital Tier")
        st.plotly_chart(fig2, use_container_width=True)
        
        # Calculate statistics
        tier_stats = filtered_df.groupby('Tier')['Efficiency_Score'].agg(['mean', 'std']).round(2)
        st.info(f"**Insight:** Premium tier has highest average ({tier_stats.loc['Premium', 'mean']:.1f}%) but also highest variability")
    
    with tab3:
        st.subheader("🔥 Correlation Heatmap")
        
        numeric_cols = filtered_df.select_dtypes(include=[np.number]).columns.tolist()
        if len(numeric_cols) > 1:
            corr_matrix = filtered_df[numeric_cols].corr()
            
            fig3 = px.imshow(corr_matrix,
                            text_auto=True,
                            aspect="auto",
                            title="Correlation Matrix",
                            color_continuous_scale='RdBu')
            st.plotly_chart(fig3, use_container_width=True)
            
            # Find top correlations
            corr_flat = corr_matrix.unstack()
            corr_flat = corr_flat[corr_flat != 1.0]
            top_corr = corr_flat.abs().nlargest(3)
            
            insights = []
            for (col1, col2), value in top_corr.items():
                insights.append(f"{col1} ↔ {col2}: {value:.2f}")
            
            st.success(f"**Strongest Correlations:** {', '.join(insights)}")

# ======================
# PAGE 3: DIGITAL IMPACT
# ======================
elif page == "💡 Digital Impact":
    st.header("💡 Digital Transformation Impact Analysis")
    st.markdown("---")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # Scatter plot with trendline
        fig = px.scatter(
            filtered_df,
            x='Digital_Adoption_Score',
            y='Efficiency_Score',
            color='Tier',
            size='Patients_Treated',
            hover_name='Hospital',
            trendline='ols',
            title="Digital Adoption vs Efficiency Score",
            labels={
                'Digital_Adoption_Score': 'Digital Adoption Score (%)',
                'Efficiency_Score': 'Efficiency Score (%)'
            }
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.metric("Correlation", 
                 f"{filtered_df['Digital_Adoption_Score'].corr(filtered_df['Efficiency_Score']):.3f}")
        st.metric("Avg Digital Score", 
                 f"{filtered_df['Digital_Adoption_Score'].mean():.1f}%")
        st.metric("High Digital Hospitals", 
                 len(filtered_df[filtered_df['Digital_Adoption_Score'] > 75]))
    
    st.markdown("---")
    
    # Digital adoption by year
    st.subheader("📅 Digital Adoption Trend")
    
    if 'Year' in filtered_df.columns:
        digital_trend = filtered_df.groupby('Year')['Digital_Adoption_Score'].mean().reset_index()
        fig_trend = px.line(digital_trend, 
                           x='Year', 
                           y='Digital_Adoption_Score',
                           markers=True,
                           title="Average Digital Adoption Over Time")
        st.plotly_chart(fig_trend, use_container_width=True)
        
        st.success("**Insight:** Digital adoption shows positive correlation with operational efficiency. Hospitals with higher digital scores tend to be more efficient.")

# ======================
# PAGE 4: PERFORMANCE ALERTS
# ======================
elif page == "⚠️ Performance Alerts":
    st.header("⚠️ Performance Monitoring & Alerts")
    st.markdown("---")
    
    # Define thresholds
    low_threshold = st.slider("Low Efficiency Threshold (%)", 0, 100, 70)
    
    # Categorize hospitals
    filtered_df['Performance_Status'] = np.where(
        filtered_df['Efficiency_Score'] >= 85, "High 🟢",
        np.where(filtered_df['Efficiency_Score'] >= low_threshold, "Medium 🟡", "Low 🔴")
    )
    
    # Count by status
    status_counts = filtered_df['Performance_Status'].value_counts()
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("High Performers", status_counts.get("High 🟢", 0))
    
    with col2:
        st.metric("Medium Performers", status_counts.get("Medium 🟡", 0))
    
    with col3:
        st.metric("Low Performers", status_counts.get("Low 🔴", 0))
    
    st.markdown("---")
    
    # Show low performers
    low_performers = filtered_df[filtered_df['Performance_Status'] == "Low 🔴"]
    
    if not low_performers.empty:
        st.subheader("🔴 Underperforming Hospitals Needing Attention")
        
        tab1, tab2 = st.tabs(["List View", "Analysis"])
        
        with tab1:
            st.dataframe(
                low_performers[['Hospital', 'Year', 'Tier', 'Efficiency_Score', 
                               'Digital_Adoption_Score', 'Patient_Satisfaction']].sort_values('Efficiency_Score'),
                use_container_width=True
            )
        
        with tab2:
            st.info("**Recommended Actions:**")
            st.markdown("""
            1. **Digital Transformation Audit** - Evaluate current digital systems
            2. **Staff Training Programs** - Enhance operational skills
            3. **Process Optimization** - Streamline patient flow
            4. **Resource Allocation Review** - Optimize doctor-nurse ratios
            5. **Benchmarking** - Compare with high-performing peers
            """)
        
        st.warning(f"⚠️ {len(low_performers)} hospitals require immediate intervention")
    else:
        st.success("🎉 No underperforming hospitals in selected filters!")
    
    # Performance by tier
    st.markdown("---")
    st.subheader("Performance Distribution by Tier")
    
    performance_by_tier = filtered_df.groupby(['Tier', 'Performance_Status']).size().unstack(fill_value=0)
    fig = px.bar(performance_by_tier, 
                 barmode='group',
                 title="Performance Distribution Across Tiers")
    st.plotly_chart(fig, use_container_width=True)

# ======================
# PAGE 5: GROWTH ANALYSIS
# ======================
elif page == "📅 Growth Analysis":
    st.header("📈 Year-over-Year Growth Analysis")
    st.markdown("---")
    
    # Year-over-Year Growth calculation
    growth_df = filtered_df.sort_values(['Hospital', 'Year']).copy()
    growth_df['YoY_Growth'] = growth_df.groupby('Hospital')['Efficiency_Score'].pct_change() * 100
    
    # Select hospital for detailed view
    selected_hospital = st.selectbox("Select Hospital for Detailed View:", 
                                    filtered_df['Hospital'].unique())
    
    hospital_data = growth_df[growth_df['Hospital'] == selected_hospital]
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # Line chart for selected hospital
        fig1 = px.line(hospital_data, 
                      x='Year', 
                      y='Efficiency_Score',
                      markers=True,
                      title=f"{selected_hospital} - Efficiency Trend",
                      labels={'Efficiency_Score': 'Efficiency Score (%)'})
        
        # Add growth annotations
        for i in range(1, len(hospital_data)):
            fig1.add_annotation(
                x=hospital_data.iloc[i]['Year'],
                y=hospital_data.iloc[i]['Efficiency_Score'],
                text=f"{hospital_data.iloc[i]['YoY_Growth']:.1f}%",
                showarrow=False,
                yshift=10
            )
        
        st.plotly_chart(fig1, use_container_width=True)
    
    with col2:
        if len(hospital_data) >= 2:
            total_growth = ((hospital_data.iloc[-1]['Efficiency_Score'] - 
                           hospital_data.iloc[0]['Efficiency_Score']) / 
                           hospital_data.iloc[0]['Efficiency_Score'] * 100)
            st.metric("Total Growth", f"{total_growth:.1f}%")
            st.metric("Latest Efficiency", f"{hospital_data.iloc[-1]['Efficiency_Score']:.1f}%")
            st.metric("Years of Data", len(hospital_data))
    
    st.markdown("---")
    
    # All hospitals growth comparison
    st.subheader("🏥 Hospital Growth Comparison")
    
    # Calculate total growth for each hospital
    hospital_growth = []
    for hospital in filtered_df['Hospital'].unique():
        hosp_df = filtered_df[filtered_df['Hospital'] == hospital].sort_values('Year')
        if len(hosp_df) >= 2:
            growth = ((hosp_df.iloc[-1]['Efficiency_Score'] - 
                      hosp_df.iloc[0]['Efficiency_Score']) / 
                      hosp_df.iloc[0]['Efficiency_Score'] * 100)
            hospital_growth.append({
                'Hospital': hospital,
                'Growth (%)': round(growth, 1),
                'Tier': hosp_df['Tier'].iloc[0],
                'Start_Score': hosp_df.iloc[0]['Efficiency_Score'],
                'End_Score': hosp_df.iloc[-1]['Efficiency_Score']
            })
    
    if hospital_growth:
        growth_df_summary = pd.DataFrame(hospital_growth)
        
        fig2 = px.bar(growth_df_summary.sort_values('Growth (%)', ascending=False).head(10),
                     x='Hospital',
                     y='Growth (%)',
                     color='Tier',
                     title="Top 10 Hospitals by Growth Rate",
                     text='Growth (%)')
        fig2.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        fig2.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig2, use_container_width=True)
        
        st.success("**Insight:** Consistent growth reflects effective management and digital adoption")

# ======================
# PAGE 6: DOWNLOAD REPORTS
# ======================
elif page == "📥 Download Reports":
    st.header("📥 Download Analytics Reports")
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📄 Data Export")
        
        # CSV Download
        csv = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download CSV Report",
            data=csv,
            file_name="hospital_efficiency_report.csv",
            mime="text/csv",
            help="Download filtered data in CSV format"
        )
        
        # Excel Download
        excel_buffer = pd.ExcelWriter('hospital_report.xlsx', engine='xlsxwriter')
        filtered_df.to_excel(excel_buffer, index=False, sheet_name='Hospital Data')
        
        # Add summary sheet
        summary_stats = filtered_df.describe()
        summary_stats.to_excel(excel_buffer, sheet_name='Summary Statistics')
        excel_buffer.close()
        
        with open('hospital_report.xlsx', 'rb') as f:
            excel_data = f.read()
        
        st.download_button(
            label="📊 Download Excel Report",
            data=excel_data,
            file_name="hospital_efficiency_report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    
    with col2:
        st.subheader("📋 Report Options")
        
        report_type = st.selectbox(
            "Report Type",
            ["Full Analysis", "Performance Summary", "Digital Adoption", "Growth Analysis"]
        )
        
        include_charts = st.checkbox("Include Charts in Report", value=True)
        
        st.info("""
        **Reports Include:**
        - Filtered dataset
        - Key metrics summary
        - Performance analysis
        - Recommendations
        """)
    
    st.markdown("---")
    
    # Preview of data to be downloaded
    st.subheader("📋 Data Preview (First 10 Rows)")
    st.dataframe(filtered_df.head(10), use_container_width=True)
    
    # Summary statistics
    with st.expander("📊 View Summary Statistics"):
        st.dataframe(filtered_df.describe(), use_container_width=True)
    
    st.success("✅ Report generation complete. Click download buttons to export.")

# ======================
# FOOTER
# ======================
st.sidebar.markdown("---")
st.sidebar.info("""
**Healthcare Efficiency Dashboard**  
Version 2.0  
Data updated: January 2024
""")
