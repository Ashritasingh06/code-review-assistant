import streamlit as st
from analyzer import analyze_code
from utils import extract_score, categorize_issues

st.title('Code Review Assistant')

code = st.text_area('Paste your Python code here')

if st.button('Review Code'):
    output = analyze_code(code)

    score = extract_score(output)
    st.subheader(f'Code Quality Score: {score}/10')

    errors, warnings, conventions = categorize_issues(output)

    st.subheader('Errors')
    st.text('\n'.join(errors) if errors else 'No errors found')

    st.subheader('Warnings')
    st.text('\n'.join(warnings) if warnings else 'No warnings found')

    st.subheader('Style Suggestions')
    st.text('\n'.join(conventions) if conventions else 'No style issues found')

    st.subheader('Raw pylint Output')
    st.text(output)
