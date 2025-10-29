# 🚀 Deployment Guide

## Streamlit Cloud Deployment

### Prerequisites
- GitHub repository (✅ Already set up)
- Streamlit Cloud account

### Steps to Deploy

1. **Visit Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account

2. **Create New App**
   - Click "New app"
   - Select your repository: `Praveen-MIRJI/Olympic-data-analysis`
   - Branch: `main`
   - Main file path: `app.py`

3. **Advanced Settings (Optional)**
   - Python version: `3.9` (recommended for compatibility)
   - You can leave other settings as default

4. **Deploy**
   - Click "Deploy!"
   - Wait for the deployment to complete (usually 2-5 minutes)

### Environment Variables
No environment variables are required for this application.

### Expected Deployment URL
Your app will be available at: `https://praveen-mirji-olympic-data-analysis-app-xxxxx.streamlit.app/`

## Alternative Deployment Options

### Heroku Deployment
1. Install Heroku CLI
2. Create Heroku app: `heroku create your-app-name`
3. Push to Heroku: `git push heroku main`

### Local Development
```bash
# Clone the repository
git clone https://github.com/Praveen-MIRJI/Olympic-data-analysis.git
cd Olympic-data-analysis

# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

## Troubleshooting

### Common Issues
1. **Large CSV files**: The athlete_events.csv is ~35MB. Streamlit Cloud handles this well, but if you encounter issues, consider using a smaller dataset for demo purposes.

2. **Memory issues**: If you encounter memory issues, you can optimize by:
   - Reducing the dataset size
   - Adding more aggressive caching
   - Using data sampling for large visualizations

3. **Dependency conflicts**: All dependencies are pinned in requirements.txt for stability.

### Performance Optimization
- Data is cached using `@st.cache_data`
- Large visualizations are optimized for performance
- Interactive elements are responsive

## Features Included in Deployment
✅ Professional UI with modern styling
✅ Interactive Plotly visualizations
✅ Medal tally analysis with filtering
✅ Olympic growth trends dashboard
✅ Country-wise performance analysis
✅ Athlete demographics analysis
✅ Responsive design for mobile/desktop

## Support
If you encounter any deployment issues, check:
1. Streamlit Cloud logs
2. GitHub repository structure
3. Requirements.txt dependencies
4. Python version compatibility