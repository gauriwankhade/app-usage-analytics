# 📱 App Usage Analytics Dashboard

> **Transform Excel data into an interactive, fully functional web application!**

An interactive, fully functional web application for analyzing app usage data across multiple users. Built with Streamlit, this dashboard provides powerful filtering capabilities, real-time visualizations, and PDF report generation.

## 🎯 Project Overview

**The Journey**: "I can make an app that anyone can use?"

This project demonstrates how to transform static Excel/CSV data into a dynamic, interactive web application that anyone can use to explore and understand their data through beautiful visualizations and insights.

## 💬 Original Prompt

This application was generated using the following prompt/requirements:

```
EXCEL → INTERACTIVE DATA APP
The Journey: "I can make a app that anyone can use?"
What to build:

* Use Cursor to create fully functional app using any stack
* Learn: Sliders, dropdowns, filters, real-time charts
also generate, download pdf with all charts and everything

USE CASE: App Usage Analytics (Across Many Users) we have data that has many popular used apps data which should draw some meaningful, interesting, fun insights and some charts, pie or visual elements
```

**Key Requirements from the Prompt:**
- ✅ Transform Excel/CSV data into an interactive web app
- ✅ Implement sliders, dropdowns, and filters
- ✅ Create real-time charts that update with filters
- ✅ Generate and download PDF reports with all charts
- ✅ Focus on App Usage Analytics across many users
- ✅ Provide meaningful, interesting, and fun insights
- ✅ Include various chart types (pie charts, bar charts, line charts, heatmaps)
- ✅ Make it accessible - "anyone can use"

### 📋 Prompt Requirements → Implementation Mapping

| Requirement | Implementation |
|------------|----------------|
| **"Use Cursor to create fully functional app"** | Built using Streamlit framework for rapid web app development |
| **"Sliders, dropdowns, filters"** | ✅ Date range picker, category/region/age/device dropdowns, usage minutes slider |
| **"Real-time charts"** | ✅ All 7 chart types update instantly when filters change using Plotly |
| **"Generate, download PDF with all charts"** | ✅ Complete PDF report generation with ReportLab including all visualizations |
| **"App Usage Analytics (Across Many Users)"** | ✅ Analyzes 80k+ rows of multi-user app usage data |
| **"Meaningful, interesting, fun insights"** | ✅ Auto-generated insights showing popular apps, peak days, demographics, regional patterns |
| **"Charts, pie or visual elements"** | ✅ 7 different visualization types: pie charts, bar charts, line charts, heatmaps |
| **"Anyone can use"** | ✅ Intuitive UI with sidebar filters, no coding required to use |

## ✨ Features

### 🎛️ Interactive Filters
- **Date Range Picker**: Filter data by specific date ranges with easy calendar selection
- **Category Dropdown**: Filter by app categories (Social Media, Shopping, Entertainment, Travel, etc.)
- **Region Dropdown**: Filter by geographic regions (Asia, Europe, North America, etc.)
- **Age Group Dropdown**: Filter by user age groups (18-24, 25-34, 35-44, etc.)
- **Device Type Dropdown**: Filter by iOS/Android
- **Usage Minutes Slider**: Filter by usage time range with real-time updates

### 📊 Real-Time Visualizations
- 📈 **Category Distribution**: Interactive pie chart showing usage by category with percentages
- 🏆 **Top 10 Apps**: Horizontal bar chart of most used apps with color gradients
- 📅 **Daily Usage Trend**: Line chart showing usage patterns over time with markers
- 🌍 **Regional Usage**: Bar chart comparing usage across different regions
- 👥 **Age Group Analysis**: Bar chart showing usage by age demographics
- 📱 **Device Type Distribution**: Pie chart comparing iOS vs Android usage
- 🔥 **Usage Heatmap**: Visual heatmap showing category usage patterns over time

### 📈 Key Metrics Dashboard
- **Total Users**: Number of unique users in the filtered dataset
- **Total Usage Time**: Displayed in both minutes and hours
- **Total Sessions**: Aggregate session count
- **Total App Opens**: Total number of app opens

### 💡 Insights & Analytics
- Automatically generated insights from the data
- Most popular apps identification
- Peak usage days detection
- Demographic analysis
- Regional usage patterns
- Category preferences

### 📄 PDF Report Generation
- Generate comprehensive PDF reports with all charts
- Includes key metrics tables, top apps ranking, and insights
- Download-ready format for sharing and presentations
- Professional formatting with charts and data tables

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- `app_usage_data.csv` file in the project directory

### Quick Start

1. **Navigate to the project directory**
   ```bash
   cd /Users/gaurianilwankhade/Desktop/workspace-sc/fun-projects/project
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   Or if you prefer using a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   - The app will automatically open in your default browser
   - Usually available at `http://localhost:8501`
   - If it doesn't open automatically, navigate to the URL shown in the terminal

### First Time Setup

1. Ensure your `app_usage_data.csv` file is in the same directory as `app.py`
2. The CSV should have the columns listed in the "Data Format" section below
3. Run the app and start exploring your data!

## 📊 Data Format

The application expects a CSV file named `app_usage_data.csv` with the following columns:

- `user_id`: Unique identifier for each user
- `app_name`: Name of the application
- `category`: Category of the app (e.g., Social Media, Shopping, Entertainment)
- `date`: Date of usage (YYYY-MM-DD format)
- `usage_minutes`: Total minutes of usage
- `sessions`: Number of sessions
- `opens`: Number of app opens
- `device_type`: Device type (iOS, Android)
- `age_group`: Age group of the user (e.g., 18-24, 25-34)
- `region`: Geographic region (e.g., Asia, Europe, North America)

## 🎯 Usage Guide

### Step 1: Apply Filters
Use the sidebar filters to narrow down your analysis:
- **Date Range**: Click the date picker to select a specific time period
- **Category**: Choose specific app categories or select "All"
- **Region**: Filter by geographic region or view all regions
- **Age Group**: Analyze specific demographics or all age groups
- **Device Type**: Compare iOS vs Android or view both
- **Usage Minutes Slider**: Drag to filter by minimum/maximum usage time

**Tip**: Filters work together - you can combine multiple filters for precise analysis!

### Step 2: Explore Visualizations
- All charts update **instantly** when you change filters
- **Hover** over any chart element for detailed tooltips
- **Zoom and Pan**: Click and drag on charts to zoom in/out
- **Download Charts**: Use the camera icon on any Plotly chart to download as PNG

### Step 3: Review Insights
Scroll down to see automatically generated insights:
- Most popular apps
- Peak usage patterns
- Demographic trends
- Regional differences

### Step 4: Generate PDF Report
1. Click the **"Generate PDF Report"** button at the bottom
2. Wait for the report to be generated (usually takes a few seconds)
3. Click **"Download PDF Report"** to save it to your computer
4. The PDF includes:
   - All key metrics
   - Top apps table
   - All visualizations
   - Comprehensive insights

## 📊 Example Use Cases

### Use Case 1: Analyze Social Media Usage
1. Select "Social Media" from the Category dropdown
2. Choose a specific date range (e.g., last month)
3. View which social media apps are most popular
4. Compare usage across different age groups

### Use Case 2: Regional Comparison
1. Select a specific region from the Region dropdown
2. Compare with other regions by changing the filter
3. Identify regional preferences and patterns
4. Export PDF report for presentation

### Use Case 3: Device Type Analysis
1. Filter by "iOS" or "Android" device type
2. Compare usage patterns between platforms
3. Identify platform-specific app preferences
4. Analyze session patterns by device

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| **Streamlit** | Web application framework - makes it easy to build interactive dashboards |
| **Pandas** | Data manipulation and analysis - handles CSV loading and filtering |
| **Plotly** | Interactive visualizations - creates beautiful, interactive charts |
| **ReportLab** | PDF generation - creates professional PDF reports |
| **Matplotlib/Seaborn** | Additional chart generation for PDFs - static chart rendering |
| **NumPy** | Numerical computations - data processing support |

## 📁 Project Structure

```
project/
├── app.py                    # Main Streamlit application
├── app_usage_data.csv        # Data file (your Excel data)
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── .gitignore               # Git ignore file
```

## 🔧 Configuration

### Customizing the App

You can customize the app by modifying `app.py`:

- **Change colors**: Modify the `color_discrete_sequence` parameters in chart functions
- **Add new visualizations**: Add new chart sections following the existing pattern
- **Modify insights**: Edit the `create_insights()` function to add custom insights
- **Change date format**: Modify date formatting in the date picker section

### Performance Tips

- The app uses `@st.cache_data` to cache the loaded data for better performance
- For very large datasets (>100k rows), consider adding pagination or sampling
- PDF generation may take longer with very large filtered datasets

## 📝 Notes

- ✅ The application caches data for better performance
- ✅ Large datasets (80k+ rows) are handled efficiently with pandas
- ✅ All visualizations are responsive and work on different screen sizes
- ✅ PDF reports include all charts and can be customized
- ✅ Missing data is automatically handled (filled with 0 or excluded)
- ✅ The app works with any CSV file matching the expected format

## 🐛 Troubleshooting

### Common Issues

**Issue**: "ModuleNotFoundError" when running the app
- **Solution**: Make sure you've installed all dependencies: `pip install -r requirements.txt`

**Issue**: "FileNotFoundError: app_usage_data.csv"
- **Solution**: Ensure the CSV file is in the same directory as `app.py`

**Issue**: Charts not updating when filters change
- **Solution**: This is usually a browser cache issue. Try refreshing the page (Ctrl+R or Cmd+R)

**Issue**: PDF generation is slow
- **Solution**: This is normal for large datasets. The PDF includes multiple charts and may take 10-30 seconds

## 🚀 Deployment Options

### Local Development
- Run `streamlit run app.py` for local development

### Streamlit Cloud (Free)
1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Deploy with one click!

### Other Options
- Docker containerization
- Heroku deployment
- AWS/Azure/GCP deployment

## 🎓 Learning Outcomes

By building this app, you'll learn:

### Core Skills
- ✅ Creating interactive web applications with Streamlit
- ✅ Implementing filters (sliders, dropdowns, date pickers)
- ✅ Building real-time charts and visualizations
- ✅ Data analysis and insights generation
- ✅ PDF generation with charts and tables
- ✅ Data preprocessing and cleaning
- ✅ Responsive dashboard design

### Advanced Concepts
- Data caching for performance optimization
- Interactive data filtering and querying
- Multi-format data export (PDF)
- Professional report generation
- User experience design for data applications

## 📚 Additional Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Plotly Python Documentation](https://plotly.com/python/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [ReportLab User Guide](https://www.reportlab.com/docs/reportlab-userguide.pdf)

## 🤝 Contributing

Feel free to fork this project and add your own features:
- Additional chart types
- More filter options
- Export to other formats (Excel, CSV)
- User authentication
- Data upload functionality

## 📄 License

This project is open source and available for educational purposes.

## 🙏 Acknowledgments

- Built with Streamlit
- Data visualization powered by Plotly
- PDF generation by ReportLab

---

**Built with ❤️ using Cursor AI**

*Transform your Excel data into interactive insights!*
