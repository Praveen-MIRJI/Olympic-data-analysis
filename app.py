import streamlit as st
import pandas as pd
import preprocessor, helper
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.figure_factory as ff
import numpy as np

# Page configuration
st.set_page_config(
    page_title="🏅 Olympics Analytics Dashboard",
    page_icon="🏅",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #FF6B6B, #4ECDC4, #45B7D1, #96CEB4, #FFEAA7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    
    .metric-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .sidebar-content {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    
    .stSelectbox > div > div {
        background-color: #f0f2f6;
        border-radius: 10px;
    }
    
    .plot-container {
        background: white;
        padding: 1rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
    }
    
    .stDataFrame {
        background: white;
        border-radius: 10px;
        overflow: hidden;
    }
</style>
""", unsafe_allow_html=True)

# Load and preprocess data
@st.cache_data
def load_data():
    df = pd.read_csv('athlete_events.csv')
    region_df = pd.read_csv('noc_regions.csv')
    return preprocessor.preprocess(df, region_df)

df = load_data()

# Header
st.markdown('<h1 class="main-header">🏅 Olympics Analytics Dashboard</h1>', unsafe_allow_html=True)

# Sidebar with navigation
with st.sidebar:
    st.image('https://upload.wikimedia.org/wikipedia/commons/thumb/5/5c/Olympic_rings_without_rims.svg/1200px-Olympic_rings_without_rims.svg.png', width=200)
    
    st.markdown("### 🏅 Navigation")
    user_menu = st.radio(
        "Select Analysis Type:",
        ["🏆 Medal Tally", "📊 Overall Analysis", "🌍 Country Analysis", "👤 Athlete Analysis"],
        index=0
    )

if user_menu == '🏆 Medal Tally':
    # Header Section
    st.markdown("## 🏆 Medal Tally Analysis")
    st.markdown("*Explore medal distributions across countries and years*")
    st.markdown("---")
    
    # Filters Section
    with st.sidebar:
        st.markdown("### 🎯 Filters")
        years, country = helper.country_year_list(df)
        selected_year = st.selectbox("📅 Select Year", years)
        selected_country = st.selectbox("🌍 Select Country", country)

    medal_tally = helper.fetch_medal_tally(df, selected_year, selected_country)
    
    # Dynamic title based on selection
    if selected_year == 'Overall' and selected_country == 'Overall':
        title = "🌟 Overall Medal Tally"
    elif selected_year != 'Overall' and selected_country == 'Overall':
        title = f"🏅 Medal Tally - {selected_year} Olympics"
    elif selected_year == 'Overall' and selected_country != 'Overall':
        title = f"🇺🇳 {selected_country} - Overall Performance"
    else:
        title = f"🎯 {selected_country} - {selected_year} Olympics"
    
    # Results Section
    st.markdown(f"### {title}")
    st.markdown("")  # Add spacing
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("#### 📊 Medal Distribution Chart")
        # Enhanced medal tally table
        if not medal_tally.empty:
            # Create interactive bar chart
            fig = go.Figure()
            
            fig.add_trace(go.Bar(
                name='🥇 Gold',
                x=medal_tally.iloc[:, 0],
                y=medal_tally['Gold'],
                marker_color='#FFD700',
                hovertemplate='<b>%{x}</b><br>Gold: %{y}<extra></extra>'
            ))
            
            fig.add_trace(go.Bar(
                name='🥈 Silver',
                x=medal_tally.iloc[:, 0],
                y=medal_tally['Silver'],
                marker_color='#C0C0C0',
                hovertemplate='<b>%{x}</b><br>Silver: %{y}<extra></extra>'
            ))
            
            fig.add_trace(go.Bar(
                name='🥉 Bronze',
                x=medal_tally.iloc[:, 0],
                y=medal_tally['Bronze'],
                marker_color='#CD7F32',
                hovertemplate='<b>%{x}</b><br>Bronze: %{y}<extra></extra>'
            ))
            
            fig.update_layout(
                title="Medal Distribution",
                xaxis_title="Country/Region",
                yaxis_title="Number of Medals",
                barmode='group',
                template='plotly_white',
                height=500,
                showlegend=True
            )
            
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("#### 📈 Key Statistics")
        # Medal statistics
        if not medal_tally.empty:
            total_gold = medal_tally['Gold'].sum()
            total_silver = medal_tally['Silver'].sum()
            total_bronze = medal_tally['Bronze'].sum()
            total_medals = medal_tally['total'].sum()
            
            st.metric("🥇 Total Gold", total_gold)
            st.metric("🥈 Total Silver", total_silver)
            st.metric("🥉 Total Bronze", total_bronze)
            st.metric("🏅 Total Medals", total_medals)
    
    # Data Table Section
    st.markdown("---")
    st.markdown("### 📊 Detailed Medal Table")
    if not medal_tally.empty:
        st.dataframe(
            medal_tally,
            use_container_width=True,
            height=400
        )
    else:
        st.info("No medal data available for the selected filters.")

elif user_menu == '📊 Overall Analysis':
    # Header Section
    st.markdown("## 📊 Overall Olympics Analysis")
    st.markdown("*Comprehensive statistics and trends across Olympic history*")
    st.markdown("---")
    
    # Calculate statistics
    editions = df['Year'].unique().shape[0] - 1
    cities = df['City'].unique().shape[0]
    sports = df['Sport'].unique().shape[0]
    events = df['Event'].unique().shape[0]
    athletes = df['Name'].unique().shape[0]
    nations = df['region'].unique().shape[0]

    # Key metrics with enhanced styling
    st.markdown("### 🎯 Key Olympic Statistics")
    
    col1, col2, col3, col4, col5, col6 = st.columns(6)
    
    with col1:
        st.metric("🏛️ Editions", editions, delta="Historical")
    with col2:
        st.metric("🏙️ Host Cities", cities, delta="Unique")
    with col3:
        st.metric("⚽ Sports", sports, delta="Categories")
    with col4:
        st.metric("🎯 Events", events, delta="Competitions")
    with col5:
        st.metric("👥 Athletes", f"{athletes:,}", delta="Participants")
    with col6:
        st.metric("🌍 Nations", nations, delta="Countries")
    
    # Time series analysis
    st.markdown("---")
    st.markdown("### 📈 Olympic Growth Over Time")
    st.markdown("")  # Add spacing
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🌍 Participation Trends")
        # Nations participation over time
        nations_over_time = helper.data_over_time(df, 'region')
        fig_nations = px.area(
            nations_over_time, 
            x="Edition", 
            y="region",
            title="🌍 Participating Nations Growth",
            labels={"region": "Number of Nations", "Edition": "Olympic Year"},
            color_discrete_sequence=["#FF6B6B"]
        )
        fig_nations.update_layout(
            template='plotly_white',
            title_font_size=16,
            height=400
        )
        st.plotly_chart(fig_nations, use_container_width=True)
        
        # Athletes over time
        athlete_over_time = helper.data_over_time(df, 'Name')
        fig_athletes = px.area(
            athlete_over_time, 
            x="Edition", 
            y="Name",
            title="👥 Athletes Participation Growth",
            labels={"Name": "Number of Athletes", "Edition": "Olympic Year"},
            color_discrete_sequence=["#4ECDC4"]
        )
        fig_athletes.update_layout(
            template='plotly_white',
            title_font_size=16,
            height=400
        )
        st.plotly_chart(fig_athletes, use_container_width=True)
    
    with col2:
        st.markdown("#### 🎯 Events & Comparisons")
        # Events over time
        events_over_time = helper.data_over_time(df, 'Event')
        fig_events = px.area(
            events_over_time, 
            x="Edition", 
            y="Event",
            title="🎯 Events Growth Over Time",
            labels={"Event": "Number of Events", "Edition": "Olympic Year"},
            color_discrete_sequence=["#45B7D1"]
        )
        fig_events.update_layout(
            template='plotly_white',
            title_font_size=16,
            height=400
        )
        st.plotly_chart(fig_events, use_container_width=True)
        
        # Combined growth chart
        combined_data = pd.DataFrame({
            'Year': nations_over_time['Edition'],
            'Nations': nations_over_time['region'],
            'Events': events_over_time['Event'],
            'Athletes': athlete_over_time['Name']
        })
        
        fig_combined = go.Figure()
        fig_combined.add_trace(go.Scatter(
            x=combined_data['Year'], 
            y=combined_data['Nations'],
            mode='lines+markers',
            name='Nations',
            line=dict(color='#FF6B6B', width=3)
        ))
        fig_combined.add_trace(go.Scatter(
            x=combined_data['Year'], 
            y=combined_data['Events']/10,  # Scale down for visibility
            mode='lines+markers',
            name='Events (÷10)',
            line=dict(color='#45B7D1', width=3)
        ))
        
        fig_combined.update_layout(
            title="📊 Olympic Growth Comparison",
            xaxis_title="Year",
            yaxis_title="Count",
            template='plotly_white',
            height=400
        )
        st.plotly_chart(fig_combined, use_container_width=True)

    # Enhanced heatmap
    st.markdown("---")
    st.markdown("### 🔥 Sports Events Evolution Heatmap")
    st.markdown("*Interactive heatmap showing the evolution of sports events across Olympic history*")
    st.markdown("")  # Add spacing
    
    x = df.drop_duplicates(['Year', 'Sport', 'Event'])
    pivot_data = x.pivot_table(index='Sport', columns='Year', values='Event', aggfunc='count').fillna(0).astype('int')
    
    # Create interactive heatmap with Plotly and annotations
    fig_heatmap = go.Figure(data=go.Heatmap(
        z=pivot_data.values,
        x=pivot_data.columns,
        y=pivot_data.index,
        colorscale='Viridis',
        hoverongaps=False,
        hovertemplate='<b>%{y}</b><br>Year: %{x}<br>Events: %{z}<extra></extra>',
        showscale=True,
        colorbar=dict(title="Number of Events")
    ))
    
    # Add text annotations for better readability
    annotations = []
    for i, sport in enumerate(pivot_data.index):
        for j, year in enumerate(pivot_data.columns):
            value = pivot_data.iloc[i, j]
            if value > 0:  # Only show non-zero values
                annotations.append(
                    dict(
                        x=year,
                        y=sport,
                        text=str(int(value)),
                        showarrow=False,
                        font=dict(color="white" if value > pivot_data.values.max()/2 else "black", size=10)
                    )
                )
    
    fig_heatmap.update_layout(
        title="Number of Events by Sport Over Time",
        xaxis_title="Olympic Year",
        yaxis_title="Sport",
        height=800,
        template='plotly_white',
        annotations=annotations
    )
    
    st.plotly_chart(fig_heatmap, use_container_width=True)

    # Most successful athletes
    st.markdown("---")
    st.markdown("### 🏆 Most Successful Athletes")
    st.markdown("*Analyze the most successful athletes overall or by specific sport*")
    st.markdown("")  # Add spacing
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        sport_list = df['Sport'].unique().tolist()
        sport_list.sort()
        sport_list.insert(0, 'Overall')
        selected_sport = st.selectbox('🏃 Select Sport Category', sport_list)
    
    with col2:
        successful_athletes = helper.most_successful(df, selected_sport)
        
        if not successful_athletes.empty:
            # Create bar chart for top athletes
            fig_athletes = px.bar(
                successful_athletes.head(10),
                x='Medals',
                y='Name',
                orientation='h',
                title=f"Top 10 Athletes - {selected_sport}",
                color='Medals',
                color_continuous_scale='Reds',
                text='Medals'
            )
            fig_athletes.update_layout(
                height=500,
                template='plotly_white',
                yaxis={'categoryorder': 'total ascending'}
            )
            fig_athletes.update_traces(textposition='outside')
            st.plotly_chart(fig_athletes, use_container_width=True)
    
    # Enhanced data table
    st.markdown("---")
    st.markdown("### 📋 Detailed Athletes Data")
    if not successful_athletes.empty:
        st.dataframe(
            successful_athletes,
            use_container_width=True,
            height=300
        )
    else:
        st.info("No athlete data available for the selected sport.")

elif user_menu == '🌍 Country Analysis':
    # Header Section
    st.markdown("## 🌍 Country-wise Performance Analysis")
    st.markdown("*Deep dive into individual country Olympic performance*")
    st.markdown("---")

    with st.sidebar:
        st.markdown("### 🎯 Country Selection")
        country_list = df['region'].dropna().unique().tolist()
        country_list.sort()
        selected_country = st.selectbox('🌍 Select Country', country_list)

    if selected_country:
        # Country header with flag emoji (simplified)
        country_flags = {
            'USA': '🇺🇸', 'China': '🇨🇳', 'Russia': '🇷🇺', 'Germany': '🇩🇪', 
            'UK': '🇬🇧', 'France': '🇫🇷', 'Italy': '🇮🇹', 'Australia': '🇦🇺',
            'Japan': '🇯🇵', 'South Korea': '🇰🇷', 'Canada': '🇨🇦', 'Brazil': '🇧🇷'
        }
        flag = country_flags.get(selected_country, '🏳️')
        
        st.markdown(f"## {flag} {selected_country} Olympic Performance")
        st.markdown("")  # Add spacing
        
        # Medal Performance Section
        st.markdown("### 📈 Medal Performance Over Time")
        
        # Medal tally over time
        country_df = helper.yearwise_medal_tally(df, selected_country)
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            if not country_df.empty:
                # Enhanced line chart with area fill
                fig_medals = px.area(
                    country_df, 
                    x="Year", 
                    y="Medal",
                    title=f"🏅 {selected_country} - Medal Tally Over Time",
                    labels={"Medal": "Number of Medals", "Year": "Olympic Year"},
                    color_discrete_sequence=["#FF6B6B"]
                )
                fig_medals.update_layout(
                    template='plotly_white',
                    height=400,
                    title_font_size=18
                )
                fig_medals.update_traces(
                    hovertemplate='<b>Year: %{x}</b><br>Medals: %{y}<extra></extra>'
                )
                st.plotly_chart(fig_medals, use_container_width=True)
            else:
                st.warning(f"No medal data available for {selected_country}")
        
        with col2:
            if not country_df.empty:
                # Country statistics
                total_medals = country_df['Medal'].sum()
                avg_medals = country_df['Medal'].mean()
                best_year = country_df.loc[country_df['Medal'].idxmax(), 'Year'] if not country_df.empty else "N/A"
                best_performance = country_df['Medal'].max()
                
                st.metric("🏅 Total Medals", int(total_medals))
                st.metric("📊 Average per Olympics", f"{avg_medals:.1f}")
                st.metric("🌟 Best Year", f"{best_year}")
                st.metric("🔥 Best Performance", f"{best_performance} medals")

        # Sports excellence heatmap
        st.markdown("---")
        st.markdown(f"### 🎯 {selected_country} - Sports Excellence")
        st.markdown("*Medal distribution across different sports and Olympic years*")
        st.markdown("")  # Add spacing
        
        pt = helper.country_event_heatmap(df, selected_country)
        
        if not pt.empty:
            # Create interactive heatmap with annotations
            fig_heatmap = go.Figure(data=go.Heatmap(
                z=pt.values,
                x=pt.columns,
                y=pt.index,
                colorscale='RdYlBu_r',
                hoverongaps=False,
                hovertemplate='<b>%{y}</b><br>Year: %{x}<br>Medals: %{z}<extra></extra>',
                showscale=True,
                colorbar=dict(title="Number of Medals")
            ))
            
            # Add text annotations for medal counts
            annotations = []
            for i, sport in enumerate(pt.index):
                for j, year in enumerate(pt.columns):
                    value = pt.iloc[i, j]
                    if value > 0:  # Only show non-zero values
                        annotations.append(
                            dict(
                                x=year,
                                y=sport,
                                text=str(int(value)),
                                showarrow=False,
                                font=dict(color="white" if value > pt.values.max()/2 else "black", size=10)
                            )
                        )
            
            fig_heatmap.update_layout(
                title=f"{selected_country} - Medal Distribution by Sport and Year",
                xaxis_title="Olympic Year",
                yaxis_title="Sport",
                height=600,
                template='plotly_white',
                annotations=annotations
            )
            
            st.plotly_chart(fig_heatmap, use_container_width=True)
        else:
            st.info(f"No detailed sports data available for {selected_country}")

        # Top athletes
        st.markdown("---")
        st.markdown(f"### 🏆 Top 10 Athletes from {selected_country}")
        st.markdown("*Most successful athletes and their sports distribution*")
        st.markdown("")  # Add spacing
        
        top10_df = helper.most_successful_countrywise(df, selected_country)
        
        if not top10_df.empty:
            col1, col2 = st.columns([1, 1])
            
            with col1:
                # Athletes bar chart
                fig_athletes = px.bar(
                    top10_df,
                    x='Medals',
                    y='Name',
                    orientation='h',
                    title=f"Medal Count by Athlete",
                    color='Medals',
                    color_continuous_scale='Oranges',
                    text='Medals'
                )
                fig_athletes.update_layout(
                    height=500,
                    template='plotly_white',
                    yaxis={'categoryorder': 'total ascending'}
                )
                fig_athletes.update_traces(textposition='outside')
                st.plotly_chart(fig_athletes, use_container_width=True)
            
            with col2:
                # Sports distribution pie chart
                sports_count = top10_df['Sport'].value_counts()
                fig_pie = px.pie(
                    values=sports_count.values,
                    names=sports_count.index,
                    title="Sports Distribution of Top Athletes"
                )
                fig_pie.update_layout(height=500)
                st.plotly_chart(fig_pie, use_container_width=True)
            
            # Enhanced data table
            st.markdown("---")
            st.markdown("### 📋 Detailed Athletes Information")
            st.dataframe(
                top10_df,
                use_container_width=True,
                height=300
            )
        else:
            st.warning(f"No athlete data available for {selected_country}")

elif user_menu == '👤 Athlete Analysis':
    # Header Section
    st.markdown("## 👤 Athlete Demographics & Performance Analysis")
    st.markdown("*Comprehensive analysis of athlete characteristics and performance patterns*")
    st.markdown("---")
    
    athlete_df = df.drop_duplicates(subset=['Name', 'region'])

    # Age distribution analysis
    st.markdown("### 📊 Age Distribution Analysis")
    st.markdown("*Age patterns across different medal categories*")
    st.markdown("")  # Add spacing
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Age distribution by medal type using histograms
        x1 = athlete_df['Age'].dropna()
        x2 = athlete_df[athlete_df['Medal'] == 'Gold']['Age'].dropna()
        x3 = athlete_df[athlete_df['Medal'] == 'Silver']['Age'].dropna()
        x4 = athlete_df[athlete_df['Medal'] == 'Bronze']['Age'].dropna()

        fig_age = go.Figure()
        
        fig_age.add_trace(go.Histogram(
            x=x1, name='Overall Age', opacity=0.7,
            marker_color='#636EFA', nbinsx=30
        ))
        fig_age.add_trace(go.Histogram(
            x=x2, name='Gold Medalist', opacity=0.7,
            marker_color='#FFD700', nbinsx=30
        ))
        fig_age.add_trace(go.Histogram(
            x=x3, name='Silver Medalist', opacity=0.7,
            marker_color='#C0C0C0', nbinsx=30
        ))
        fig_age.add_trace(go.Histogram(
            x=x4, name='Bronze Medalist', opacity=0.7,
            marker_color='#CD7F32', nbinsx=30
        ))
        
        fig_age.update_layout(
            title="Age Distribution by Medal Type",
            xaxis_title="Age",
            yaxis_title="Count",
            height=500,
            template='plotly_white',
            barmode='overlay'
        )
        st.plotly_chart(fig_age, use_container_width=True)
    
    with col2:
        # Age statistics
        age_stats = pd.DataFrame({
            'Category': ['Overall', 'Gold Medalists', 'Silver Medalists', 'Bronze Medalists'],
            'Mean Age': [x1.mean(), x2.mean(), x3.mean(), x4.mean()],
            'Median Age': [x1.median(), x2.median(), x3.median(), x4.median()],
            'Count': [len(x1), len(x2), len(x3), len(x4)]
        })
        
        fig_stats = go.Figure()
        fig_stats.add_trace(go.Bar(
            name='Mean Age',
            x=age_stats['Category'],
            y=age_stats['Mean Age'],
            marker_color='#FF6B6B'
        ))
        fig_stats.add_trace(go.Bar(
            name='Median Age',
            x=age_stats['Category'],
            y=age_stats['Median Age'],
            marker_color='#4ECDC4'
        ))
        
        fig_stats.update_layout(
            title="Age Statistics Comparison",
            xaxis_title="Medal Category",
            yaxis_title="Age",
            height=500,
            template='plotly_white'
        )
        st.plotly_chart(fig_stats, use_container_width=True)

    # Sport-specific age analysis
    st.markdown("---")
    st.markdown("### 🏃 Age Distribution by Sport (Gold Medalists)")
    st.markdown("*Age patterns of gold medalists across different sports*")
    st.markdown("")  # Add spacing
    
    # Select top sports for analysis
    sport_medal_counts = df[df['Medal'] == 'Gold']['Sport'].value_counts().head(15)
    selected_sports = sport_medal_counts.index.tolist()
    
    age_data = []
    sport_names = []
    
    for sport in selected_sports:
        temp_df = athlete_df[athlete_df['Sport'] == sport]
        sport_ages = temp_df[temp_df['Medal'] == 'Gold']['Age'].dropna()
        if len(sport_ages) > 5:  # Only include sports with sufficient data
            age_data.append(sport_ages)
            sport_names.append(sport)

    if age_data:
        fig_sports_age = go.Figure()
        
        colors = px.colors.qualitative.Set3
        for i, (ages, sport) in enumerate(zip(age_data, sport_names)):
            fig_sports_age.add_trace(go.Histogram(
                x=ages, 
                name=sport, 
                opacity=0.6,
                marker_color=colors[i % len(colors)],
                nbinsx=20
            ))
        
        fig_sports_age.update_layout(
            title="Age Distribution by Sport (Gold Medalists Only)",
            xaxis_title="Age",
            yaxis_title="Count",
            height=600,
            template='plotly_white',
            barmode='overlay'
        )
        st.plotly_chart(fig_sports_age, use_container_width=True)

    # Height vs Weight analysis
    st.markdown("---")
    st.markdown("### 📏 Physical Characteristics Analysis")
    st.markdown("*Relationship between height, weight, and performance across sports*")
    st.markdown("")  # Add spacing
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        sport_list = df['Sport'].unique().tolist()
        sport_list.sort()
        sport_list.insert(0, 'Overall')
        selected_sport = st.selectbox('🏃 Select Sport for Analysis', sport_list)
    
    with col2:
        temp_df = helper.weight_v_height(df, selected_sport)
        
        # Enhanced scatter plot with Plotly
        fig_scatter = px.scatter(
            temp_df.dropna(subset=['Weight', 'Height']),
            x='Weight',
            y='Height',
            color='Medal',
            symbol='Sex',
            title=f"Height vs Weight Analysis - {selected_sport}",
            labels={'Weight': 'Weight (kg)', 'Height': 'Height (cm)'},
            color_discrete_map={
                'Gold': '#FFD700',
                'Silver': '#C0C0C0', 
                'Bronze': '#CD7F32',
                'No Medal': '#E8E8E8'
            },
            hover_data=['Name', 'Sport', 'region']
        )
        fig_scatter.update_layout(
            height=500,
            template='plotly_white'
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

    # Gender participation analysis
    st.markdown("---")
    st.markdown("### ⚖️ Gender Participation Over Time")
    st.markdown("*Evolution of male and female participation in Olympic Games*")
    st.markdown("")  # Add spacing
    
    final = helper.men_vs_women(df)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Line chart for participation trends
        fig_gender = go.Figure()
        
        fig_gender.add_trace(go.Scatter(
            x=final['Year'],
            y=final['Male'],
            mode='lines+markers',
            name='👨 Male Athletes',
            line=dict(color='#4A90E2', width=3),
            marker=dict(size=8)
        ))
        
        fig_gender.add_trace(go.Scatter(
            x=final['Year'],
            y=final['Female'],
            mode='lines+markers',
            name='👩 Female Athletes',
            line=dict(color='#E24A90', width=3),
            marker=dict(size=8)
        ))
        
        fig_gender.update_layout(
            title="Gender Participation Trends",
            xaxis_title="Olympic Year",
            yaxis_title="Number of Athletes",
            height=500,
            template='plotly_white'
        )
        st.plotly_chart(fig_gender, use_container_width=True)
    
    with col2:
        # Gender ratio over time
        final['Total'] = final['Male'] + final['Female']
        final['Female_Percentage'] = (final['Female'] / final['Total']) * 100
        
        fig_ratio = px.area(
            final,
            x='Year',
            y='Female_Percentage',
            title="Female Participation Percentage Over Time",
            labels={'Female_Percentage': 'Female Participation (%)', 'Year': 'Olympic Year'},
            color_discrete_sequence=['#E24A90']
        )
        fig_ratio.update_layout(
            height=500,
            template='plotly_white'
        )
        st.plotly_chart(fig_ratio, use_container_width=True)
    
    # Summary statistics
    st.markdown("---")
    st.markdown("### 📈 Gender Participation Summary")
    st.markdown("*Key statistics on gender representation in Olympic Games*")
    st.markdown("")  # Add spacing
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("👨 Total Male Athletes", f"{final['Male'].sum():,}")
    with col2:
        st.metric("👩 Total Female Athletes", f"{final['Female'].sum():,}")
    with col3:
        current_male_pct = (final['Male'].iloc[-1] / (final['Male'].iloc[-1] + final['Female'].iloc[-1])) * 100
        st.metric("👨 Current Male %", f"{current_male_pct:.1f}%")
    with col4:
        current_female_pct = (final['Female'].iloc[-1] / (final['Male'].iloc[-1] + final['Female'].iloc[-1])) * 100
        st.metric("👩 Current Female %", f"{current_female_pct:.1f}%")



