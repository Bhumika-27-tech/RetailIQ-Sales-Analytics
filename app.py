from pathlib import Path
import sqlite3
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title='RetailIQ | Business Intelligence', page_icon='📊', layout='wide')
st.markdown('''<style>
.block-container {padding-top: 2.5rem; padding-bottom: 2rem; max-width: 1500px;}
[data-testid="stMetric"] {background: white; border: 1px solid #e0e7f0; border-top: 3px solid #2563eb; border-radius: 12px; padding: 16px; box-shadow: 0 3px 12px #172b4d08;}
[data-testid="stMetricValue"] {font-size: clamp(19px, 2vw, 29px); font-weight: 700;}
[data-testid="stSidebar"] {border-right: 1px solid #243b59;}
</style>''', unsafe_allow_html=True)

@st.cache_data
def load_data():
    return pd.read_csv(Path(__file__).with_name('sales.csv'), parse_dates=['date'])

def inr(value):
    digits = str(abs(round(value)))
    tail = digits[-3:]
    head = digits[:-3]
    while head:
        tail = head[-2:] + ',' + tail
        head = head[:-2]
    return ('−' if value < 0 else '') + '₹' + tail

def chart(fig):
    fig.update_layout(template='plotly_white', paper_bgcolor='#ffffff', plot_bgcolor='#ffffff', font=dict(color='#334155', family='Arial'), margin=dict(l=15,r=20,t=25,b=15), height=330, legend_title_text='')
    fig.update_xaxes(showgrid=False, automargin=True)
    fig.update_yaxes(gridcolor='#e8edf5', automargin=True)
    st.plotly_chart(fig, use_container_width=True)

df = load_data()
with st.sidebar:
    st.title('RetailIQ')
    st.caption('BUSINESS INTELLIGENCE / 01')
    page = st.radio('WORKSPACE', ['Overview','Sales Analytics','Product Performance','Reports'])
    st.divider()
    st.caption('FILTER DATA')
    regions = st.multiselect('Region', sorted(df.region.unique()), default=sorted(df.region.unique()))
    cats = st.multiselect('Category', sorted(df.category.unique()), default=sorted(df.category.unique()))
    dates = st.date_input('Date range', (df.date.min().date(), df.date.max().date()))
    st.divider()
    st.caption('Portfolio demo · Simulated retail data')

st.caption('RETAIL INTELLIGENCE  /  ' + page.upper())
st.title(page)
st.caption('Monitor sales performance and explore business opportunities. All figures are based on simulated transactions in INR.')
if len(dates) != 2:
    st.info('Select both start and end dates.'); st.stop()
f = df[df.region.isin(regions) & df.category.isin(cats) & df.date.between(pd.Timestamp(dates[0]), pd.Timestamp(dates[1]))].copy()
if f.empty:
    st.info('No transactions match these filters.'); st.stop()
rev, profit = f.revenue.sum(), f.profit.sum()
orders = f.order_id.nunique()
f['month'] = f.date.dt.to_period('M').astype(str)
monthly = f.groupby('month', as_index=False)[['revenue','profit']].sum()
category = f.groupby('category', as_index=False)[['revenue','profit']].sum()
regional = f.groupby('region', as_index=False)[['revenue','profit']].sum()
with sqlite3.connect(':memory:') as conn:
    f.to_sql('sales', conn, index=False)
    products = pd.read_sql_query('SELECT product, SUM(revenue) AS revenue, SUM(profit) AS profit, SUM(quantity) AS units FROM sales GROUP BY product ORDER BY revenue DESC', conn)

for col, label, value in zip(st.columns(4), ['Total revenue','Net profit','Orders','Profit margin'], [inr(rev), inr(profit), f'{orders:,}', f'{profit/rev:.1%}' if rev else 'N/A']):
    col.metric(label, value)
st.caption(f'{dates[0]:%d %b %Y} – {dates[1]:%d %b %Y} · {len(f):,} matching transactions')

def trend():
    st.subheader('Monthly performance')
    chart(px.line(monthly, x='month', y=['revenue','profit'], markers=True, color_discrete_sequence=['#2563eb','#059669'], labels={'month':'Month','value':'Amount (INR)','variable':'Metric'}))

def categories():
    st.subheader('Revenue by category')
    chart(px.bar(category, x='category', y='revenue', color='category', color_discrete_sequence=['#2563eb','#0d9488','#8b5cf6'], labels={'category':'Category','revenue':'Revenue (INR)'}).update_layout(showlegend=False))

def product_chart():
    st.subheader('Top products by revenue')
    chart(px.bar(products.head(10).sort_values('revenue'), x='revenue', y='product', orientation='h', color_discrete_sequence=['#2563eb'], labels={'revenue':'Revenue (INR)','product':'Product'}))

def region_chart():
    st.subheader('Profit by region')
    chart(px.bar(regional, x='region', y='profit', color_discrete_sequence=['#0d9488'], labels={'region':'Region','profit':'Profit (INR)'}))

if page == 'Overview':
    a,b = st.columns(2)
    with a: trend()
    with b: categories()
    a,b = st.columns(2)
    with a: product_chart()
    with b: region_chart()
    st.subheader('Business insights')
    best = monthly.loc[monthly.revenue.idxmax()]
    st.info(f"Top product: {products.iloc[0]['product']} ({inr(products.iloc[0]['revenue'])}). Peak revenue month: {best['month']} ({inr(best['revenue'])}). Highest-profit region: {regional.loc[regional.profit.idxmax(),'region']}.")
elif page == 'Sales Analytics':
    trend()
    a,b = st.columns(2)
    with a: categories()
    with b: region_chart()
    st.dataframe(monthly, hide_index=True, use_container_width=True)
elif page == 'Product Performance':
    product_chart()
    st.dataframe(products, hide_index=True, use_container_width=True)
else:
    st.subheader('Transaction report')
    report = f.drop(columns='month')
    st.download_button('Download filtered CSV', report.to_csv(index=False), 'filtered_sales.csv', 'text/csv')
    st.dataframe(report, hide_index=True, use_container_width=True)
