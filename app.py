import json
import streamlit as st
from simulator import generate, analyze

st.set_page_config(page_title='Offline Telemetry Lab', layout='wide')
st.title('Offline Telemetry Lab')
st.caption('Synthetic educational data only — no vehicle connection')
records = generate()
findings = analyze(records)
a,b = st.columns(2)
a.metric('Samples', len(records))
b.metric('Findings', len(findings))
st.line_chart(records, x='sample', y='value')
st.subheader('Analysis findings')
st.dataframe(findings)
st.download_button('Export report', json.dumps({'records': records, 'findings': findings}, indent=2), 'report.json', 'application/json')
