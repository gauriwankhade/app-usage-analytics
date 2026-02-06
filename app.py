import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import numpy as np
from io import BytesIO
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
import matplotlib.pyplot as plt
import seaborn as sns
import base64

# Page configuration
st.set_page_config(
    page_title="App Usage Analytics Dashboard",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and preprocess the data"""
    df = pd.read_csv('app_usage_data.csv')
    
    # Convert date column
    df['date'] = pd.to_datetime(df['date'])
    
    # Fill missing values
    df['usage_minutes'] = pd.to_numeric(df['usage_minutes'], errors='coerce').fillna(0)
    df['sessions'] = pd.to_numeric(df['sessions'], errors='coerce').fillna(0)
    df['opens'] = pd.to_numeric(df['opens'], errors='coerce').fillna(0)
    
    return df

def create_insights(df_filtered):
    """Generate interesting insights from the data"""
    insights = []
    
    total_users = df_filtered['user_id'].nunique()
    total_apps = df_filtered['app_name'].nunique()
    total_usage = df_filtered['usage_minutes'].sum()
    avg_daily_usage = df_filtered.groupby('date')['usage_minutes'].sum().mean()
    
    # Most popular app
    most_popular = df_filtered.groupby('app_name')['usage_minutes'].sum().idxmax()
    most_popular_usage = df_filtered.groupby('app_name')['usage_minutes'].sum().max()
    
    # Most active category
    top_category = df_filtered.groupby('category')['usage_minutes'].sum().idxmax()
    
    # Most active region
    top_region = df_filtered.groupby('region')['usage_minutes'].sum().idxmax()
    
    # Most active age group
    top_age = df_filtered.groupby('age_group')['usage_minutes'].sum().idxmax()
    
    # Peak usage day
    daily_usage = df_filtered.groupby('date')['usage_minutes'].sum()
    peak_day = daily_usage.idxmax()
    peak_usage = daily_usage.max()
    
    insights.append(f"📊 **Total Users Analyzed:** {total_users:,}")
    insights.append(f"📱 **Unique Apps:** {total_apps}")
    insights.append(f"⏱️ **Total Usage Time:** {total_usage:,.0f} minutes ({total_usage/60:,.1f} hours)")
    insights.append(f"📈 **Average Daily Usage:** {avg_daily_usage:,.0f} minutes")
    insights.append(f"🏆 **Most Popular App:** {most_popular} ({most_popular_usage:,.0f} minutes)")
    insights.append(f"🎯 **Top Category:** {top_category}")
    insights.append(f"🌍 **Most Active Region:** {top_region}")
    insights.append(f"👥 **Most Active Age Group:** {top_age}")
    insights.append(f"📅 **Peak Usage Day:** {peak_day.strftime('%B %d, %Y')} ({peak_usage:,.0f} minutes)")
    
    return insights

def create_pdf_report(df_filtered, charts_data):
    """Generate PDF report with all charts and insights"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=0.5*inch)
    story = []
    styles = getSampleStyleSheet()
    
    # Title
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1f77b4'),
        spaceAfter=30,
        alignment=1  # Center alignment
    )
    story.append(Paragraph("App Usage Analytics Report", title_style))
    story.append(Spacer(1, 0.2*inch))
    
    # Date
    date_style = ParagraphStyle(
        'CustomDate',
        parent=styles['Normal'],
        fontSize=12,
        alignment=1
    )
    story.append(Paragraph(f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}", date_style))
    story.append(Spacer(1, 0.3*inch))
    
    # Key Metrics
    story.append(Paragraph("Key Metrics", styles['Heading2']))
    story.append(Spacer(1, 0.1*inch))
    
    total_users = df_filtered['user_id'].nunique()
    total_usage = df_filtered['usage_minutes'].sum()
    total_sessions = df_filtered['sessions'].sum()
    total_opens = df_filtered['opens'].sum()
    
    metrics_data = [
        ['Metric', 'Value'],
        ['Total Users', f"{total_users:,}"],
        ['Total Usage (minutes)', f"{total_usage:,.0f}"],
        ['Total Sessions', f"{total_sessions:,.0f}"],
        ['Total App Opens', f"{total_opens:,.0f}"]
    ]
    
    metrics_table = Table(metrics_data, colWidths=[3*inch, 2*inch])
    metrics_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(metrics_table)
    story.append(PageBreak())
    
    # Add charts (if provided as images)
    if charts_data:
        for chart_name, chart_img in charts_data.items():
            story.append(Paragraph(chart_name, styles['Heading2']))
            story.append(Spacer(1, 0.1*inch))
            story.append(Image(chart_img, width=6*inch, height=4*inch))
            story.append(Spacer(1, 0.2*inch))
    
    # Top Apps
    story.append(Paragraph("Top 10 Apps by Usage", styles['Heading2']))
    story.append(Spacer(1, 0.1*inch))
    
    top_apps = df_filtered.groupby('app_name')['usage_minutes'].sum().nlargest(10).reset_index()
    top_apps_data = [['Rank', 'App Name', 'Total Usage (minutes)']]
    for idx, row in enumerate(top_apps.itertuples(), 1):
        top_apps_data.append([str(idx), row.app_name, f"{row.usage_minutes:,.0f}"])
    
    top_apps_table = Table(top_apps_data, colWidths=[0.5*inch, 3*inch, 2*inch])
    top_apps_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(top_apps_table)
    story.append(PageBreak())
    
    # Insights
    story.append(Paragraph("Key Insights", styles['Heading2']))
    story.append(Spacer(1, 0.1*inch))
    
    insights = create_insights(df_filtered)
    for insight in insights:
        # Remove markdown formatting for PDF
        clean_insight = insight.replace('**', '').replace('📊', '').replace('📱', '').replace('⏱️', '').replace('📈', '').replace('🏆', '').replace('🎯', '').replace('🌍', '').replace('👥', '').replace('📅', '')
        story.append(Paragraph(clean_insight, styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
    
    doc.build(story)
    buffer.seek(0)
    return buffer

def main():
    # Header
    st.markdown('<h1 class="main-header">📱 App Usage Analytics Dashboard</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Load data
    df = load_data()
    
    # Sidebar filters
    st.sidebar.header("🔍 Filters")
    
    # Date range filter
    min_date = df['date'].min().date()
    max_date = df['date'].max().date()
    
    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    
    # Category filter
    categories = ['All'] + sorted(df['category'].unique().tolist())
    selected_category = st.sidebar.selectbox("Category", categories)
    
    # Region filter
    regions = ['All'] + sorted(df['region'].unique().tolist())
    selected_region = st.sidebar.selectbox("Region", regions)
    
    # Age group filter
    age_groups = ['All'] + sorted(df['age_group'].unique().tolist())
    selected_age = st.sidebar.selectbox("Age Group", age_groups)
    
    # Device type filter
    device_types = ['All'] + sorted(df['device_type'].unique().tolist())
    selected_device = st.sidebar.selectbox("Device Type", device_types)
    
    # Usage minutes slider
    min_usage = float(df['usage_minutes'].min())
    max_usage = float(df['usage_minutes'].max())
    usage_range = st.sidebar.slider(
        "Usage Minutes Range",
        min_value=min_usage,
        max_value=max_usage,
        value=(min_usage, max_usage),
        step=1.0
    )
    
    # Apply filters
    df_filtered = df.copy()
    
    if len(date_range) == 2:
        df_filtered = df_filtered[
            (df_filtered['date'].dt.date >= date_range[0]) &
            (df_filtered['date'].dt.date <= date_range[1])
        ]
    
    if selected_category != 'All':
        df_filtered = df_filtered[df_filtered['category'] == selected_category]
    
    if selected_region != 'All':
        df_filtered = df_filtered[df_filtered['region'] == selected_region]
    
    if selected_age != 'All':
        df_filtered = df_filtered[df_filtered['age_group'] == selected_age]
    
    if selected_device != 'All':
        df_filtered = df_filtered[df_filtered['device_type'] == selected_device]
    
    df_filtered = df_filtered[
        (df_filtered['usage_minutes'] >= usage_range[0]) &
        (df_filtered['usage_minutes'] <= usage_range[1])
    ]
    
    # Display filtered data count
    st.sidebar.markdown(f"**Records:** {len(df_filtered):,}")
    
    # Main content
    if len(df_filtered) == 0:
        st.warning("No data available for the selected filters. Please adjust your filters.")
        return
    
    # Key Metrics
    st.subheader("📊 Key Metrics")
    col1, col2, col3, col4 = st.columns(4)
    
    total_users = df_filtered['user_id'].nunique()
    total_usage = df_filtered['usage_minutes'].sum()
    total_sessions = df_filtered['sessions'].sum()
    total_opens = df_filtered['opens'].sum()
    avg_session_time = df_filtered['usage_minutes'].sum() / df_filtered['sessions'].sum() if df_filtered['sessions'].sum() > 0 else 0
    
    with col1:
        st.metric("Total Users", f"{total_users:,}")
    with col2:
        st.metric("Total Usage", f"{total_usage:,.0f} min", f"{total_usage/60:,.1f} hrs")
    with col3:
        st.metric("Total Sessions", f"{total_sessions:,.0f}")
    with col4:
        st.metric("Total Opens", f"{total_opens:,.0f}")
    
    st.markdown("---")
    
    # Charts Row 1
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Usage by Category")
        category_usage = df_filtered.groupby('category')['usage_minutes'].sum().reset_index()
        category_usage = category_usage.sort_values('usage_minutes', ascending=False)
        
        fig_pie = px.pie(
            category_usage,
            values='usage_minutes',
            names='category',
            title="Category Distribution",
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_pie.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        st.subheader("🏆 Top 10 Apps")
        top_apps = df_filtered.groupby('app_name')['usage_minutes'].sum().nlargest(10).reset_index()
        top_apps = top_apps.sort_values('usage_minutes', ascending=True)
        
        fig_bar = px.bar(
            top_apps,
            x='usage_minutes',
            y='app_name',
            orientation='h',
            title="Top Apps by Usage Time",
            labels={'usage_minutes': 'Usage (minutes)', 'app_name': 'App Name'},
            color='usage_minutes',
            color_continuous_scale='Blues'
        )
        fig_bar.update_layout(yaxis={'categoryorder': 'total ascending'})
        st.plotly_chart(fig_bar, use_container_width=True)
    
    # Charts Row 2
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📅 Daily Usage Trend")
        daily_usage = df_filtered.groupby('date')['usage_minutes'].sum().reset_index()
        
        fig_line = px.line(
            daily_usage,
            x='date',
            y='usage_minutes',
            title="Usage Over Time",
            labels={'usage_minutes': 'Total Usage (minutes)', 'date': 'Date'},
            markers=True
        )
        fig_line.update_traces(line_color='#1f77b4', line_width=3)
        st.plotly_chart(fig_line, use_container_width=True)
    
    with col2:
        st.subheader("🌍 Usage by Region")
        region_usage = df_filtered.groupby('region')['usage_minutes'].sum().reset_index()
        region_usage = region_usage.sort_values('usage_minutes', ascending=False)
        
        fig_region = px.bar(
            region_usage,
            x='region',
            y='usage_minutes',
            title="Regional Usage Distribution",
            labels={'usage_minutes': 'Usage (minutes)', 'region': 'Region'},
            color='usage_minutes',
            color_continuous_scale='Viridis'
        )
        st.plotly_chart(fig_region, use_container_width=True)
    
    # Charts Row 3
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("👥 Usage by Age Group")
        age_usage = df_filtered.groupby('age_group')['usage_minutes'].sum().reset_index()
        
        fig_age = px.bar(
            age_usage,
            x='age_group',
            y='usage_minutes',
            title="Age Group Usage",
            labels={'usage_minutes': 'Usage (minutes)', 'age_group': 'Age Group'},
            color='usage_minutes',
            color_continuous_scale='Plasma'
        )
        st.plotly_chart(fig_age, use_container_width=True)
    
    with col2:
        st.subheader("📱 Device Type Distribution")
        device_usage = df_filtered.groupby('device_type')['usage_minutes'].sum().reset_index()
        
        fig_device = px.pie(
            device_usage,
            values='usage_minutes',
            names='device_type',
            title="Device Type Usage",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig_device.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_device, use_container_width=True)
    
    # Heatmap
    st.subheader("🔥 Usage Heatmap (Day vs Category)")
    heatmap_data = df_filtered.groupby(['date', 'category'])['usage_minutes'].sum().reset_index()
    heatmap_pivot = heatmap_data.pivot(index='category', columns='date', values='usage_minutes').fillna(0)
    
    fig_heatmap = px.imshow(
        heatmap_pivot,
        labels=dict(x="Date", y="Category", color="Usage (minutes)"),
        title="Usage Heatmap: Category vs Date",
        color_continuous_scale='YlOrRd',
        aspect="auto"
    )
    st.plotly_chart(fig_heatmap, use_container_width=True)
    
    # Insights Section
    st.markdown("---")
    st.subheader("💡 Key Insights")
    insights = create_insights(df_filtered)
    for insight in insights:
        st.markdown(f"- {insight}")
    
    # PDF Export
    st.markdown("---")
    st.subheader("📄 Export Report")
    
    if st.button("Generate PDF Report", type="primary"):
        with st.spinner("Generating PDF report..."):
            # For PDF, we'll create simplified versions of charts using matplotlib
            charts_data = {}
            
            # Category pie chart
            plt.figure(figsize=(8, 6))
            category_usage = df_filtered.groupby('category')['usage_minutes'].sum()
            plt.pie(category_usage.values, labels=category_usage.index, autopct='%1.1f%%')
            plt.title('Usage by Category')
            img_buffer = BytesIO()
            plt.savefig(img_buffer, format='png', bbox_inches='tight', dpi=150)
            img_buffer.seek(0)
            charts_data['Usage by Category'] = img_buffer
            plt.close()
            
            # Top apps bar chart
            plt.figure(figsize=(8, 6))
            top_apps = df_filtered.groupby('app_name')['usage_minutes'].sum().nlargest(10)
            plt.barh(range(len(top_apps)), top_apps.values)
            plt.yticks(range(len(top_apps)), top_apps.index)
            plt.xlabel('Usage (minutes)')
            plt.title('Top 10 Apps by Usage')
            plt.gca().invert_yaxis()
            img_buffer = BytesIO()
            plt.savefig(img_buffer, format='png', bbox_inches='tight', dpi=150)
            img_buffer.seek(0)
            charts_data['Top 10 Apps'] = img_buffer
            plt.close()
            
            # Daily usage trend
            plt.figure(figsize=(8, 6))
            daily_usage = df_filtered.groupby('date')['usage_minutes'].sum()
            plt.plot(daily_usage.index, daily_usage.values, marker='o')
            plt.xlabel('Date')
            plt.ylabel('Usage (minutes)')
            plt.title('Daily Usage Trend')
            plt.xticks(rotation=45)
            plt.grid(True, alpha=0.3)
            img_buffer = BytesIO()
            plt.savefig(img_buffer, format='png', bbox_inches='tight', dpi=150)
            img_buffer.seek(0)
            charts_data['Daily Usage Trend'] = img_buffer
            plt.close()
            
            pdf_buffer = create_pdf_report(df_filtered, charts_data)
            
            st.success("PDF report generated successfully!")
            st.download_button(
                label="Download PDF Report",
                data=pdf_buffer,
                file_name=f"app_usage_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                mime="application/pdf"
            )

if __name__ == "__main__":
    main()
