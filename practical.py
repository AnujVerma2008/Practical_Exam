import streamlit as st 
 
st.title('Student Profile & Grade Summary') 
 
name = st.text_input('Student Full Name:', 'Asha Sharma') 
roll_no = st.text_input('Roll Number / GU ID:', 'GU-2026-0101') 
m1 = st.number_input('Python Marks (0-100):', min_value=0.0, 
max_value=100.0, value=85.0) 
m2 = st.number_input('Data Science Marks (0-100):', min_value=0.0, 
max_value=100.0, value=78.0) 
m3 = st.number_input('AI Ethics Marks (0-100):', min_value=0.0, 
max_value=100.0, value=92.0) 
 
if st.button('Generate Grade Report'): 
    total = m1 + m2 + m3 
    avg = total / 3.0 
    cgpa = avg / 10.0
    status = 'Pass' if avg >= 40.0 else 'Fail' 
    st.success(f'Student: {name} ({roll_no}) | Total: {total:.1f} | Average: {avg:.2f}% | CGPA: {cgpa:.2f} | Status: {status}') 