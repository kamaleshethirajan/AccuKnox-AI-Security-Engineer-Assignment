
import streamlit as st
import subprocess
import sys

st.set_page_config(page_title="AccuKnox Assignment 1", layout="wide")

st.title("AccuKnox – Python Assignment")
st.write("Run and demonstrate all three assignment questions.")

questions = {
    "Question 1 - Books API and SQLite": "question1_books_api_sqlite.py",
    "Question 2 - Student Scores and Chart": "question2_student_scores.py",
    "Question 3 - CSV Import and SQLite": "question3_csv_to_sqlite.py"
}

def run_script(filename):
    result = subprocess.run(
        [sys.executable, filename],
        capture_output=True,
        text=True
    )
    st.code(result.stdout or "No output")
    if result.stderr:
        st.error(result.stderr)
    if result.returncode == 0:
        st.success("Program finished successfully.")
    else:
        st.error("Program returned an error.")

for title, filename in questions.items():
    st.subheader(title)
    if st.button("Run " + title, key=filename):
        run_script(filename)

if st.button("Run All Questions"):
    for title, filename in questions.items():
        st.subheader(title)
        run_script(filename)
