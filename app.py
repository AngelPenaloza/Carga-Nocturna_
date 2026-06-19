import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title='Dashboard REH', layout='wide')
st.title('Dashboard REH')
st.caption('Dashboard actualizable y publicable')

uploaded = st.file_uploader('Sube REH.xlsx', type=['xlsx'])
if uploaded:
    xls = pd.ExcelFile(uploaded)
    st.sidebar.header('Control')
    sheet = st.sidebar.selectbox('Hoja', xls.sheet_names)
    df = pd.read_excel(uploaded, sheet_name=sheet)
    st.dataframe(df, use_container_width=True)
    st.info('Aquí se agregarán los KPI y gráficos por empresa.')
else:
    st.warning('Carga el archivo para iniciar.')
