
import streamlit as st
from ollama import Client

# Page Title
st.markdown("""
<h1 style="
background: linear-gradient(to right, #ff4b2b, #ff416c);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
font-size: 30px;
font-weight: 800;
text-align:center;">
✨ AI Assistant For Your Test Case Design Requirements
</h1>
""", unsafe_allow_html=True)

# Ollama Client
client = Client(host="http://localhost:11434")

# Dropdown
module_type = st.selectbox(
    "Select Application Type",
    ["Select","Web App", "Mobile App", "API", "E-commerce"]
)
download_format = st.selectbox(
    "Select Format to Download the response File",
    ["Select","CSV", "TXT", "XLSX", "PDF"]
)
# Input
module_name = st.text_input("Enter Module Name")
test_case_count = st.slider(
"Select Number of Test Cases",
min_value=1,
max_value=50,
value=1,
step=5
)


# Session State
if "answer" not in st.session_state:
    st.session_state.answer = ""

# Generate Button
if st.button("Generate"):

    # Validation
    if module_name.strip() == "":
        st.warning("Please enter Module Name")

    else:

        with st.spinner("Generating test cases..."):

            # Prompt
            prompt = f"""
You are a Senior Software QA Engineer.

Generate ONLY 5 professional software manual test cases for:

MODULE: {module_name}

APPLICATION TYPE: {module_type}

STRICT RULES:

1. Generate realistic and detailed test cases.
2. Fill ALL columns completely.
3. Do NOT leave any field empty.
4. Do NOT repeat table headers as data.
5. Do NOT generate generic text.
6. Expected Result must be specific and meaningful.
7. Test Steps must be numbered.
8. Test Data must contain realistic values.
9. Output ONLY markdown table.
10. Do NOT include explanations before or after table.

Table Columns:
| Test Case ID | Test Scenario | Test Steps | Test Data | Expected Result | Priority |

Example of GOOD Expected Result:
"System should display validation message when invalid input is submitted."

Example of BAD Expected Result:
"The result is a result."

Generate exact {test_case_count} high-quality test cases.
"""

            try:

                # AI Response
                response = client.chat(
                    model="gemma3:1b",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    options={
                        "temperature": 0.1,
                        "top_p": 0.9,
                        "repeat_penalty": 1.3,
                        "num_predict": 4000
                    }
                )

                # Extract Response
                st.session_state.answer = response['message']['content']

            except Exception as e:
                st.error(f"Error: {e}")

# Display Output
if st.session_state.answer:
    st.markdown(st.session_state.answer)


     #Select File Format
if download_format == "CSV": st.download_button( label="Download CSV", data=st.session_state.answer, file_name='test_cases.csv', mime='text/csv')
elif download_format=='TXT': st.download_button( label="Download TXT", data=st.session_state.answer, file_name='test_cases.txt', mime='text/plain')
elif download_format=='XLSX':st.download_button( label="Download Excel", data=st.session_state.answer, file_name='test_cases.xlsx', mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')    # Download Button
elif download_format=='PDF': st.download_button( label="Download PDF", data=st.session_state.answer, file_name='test_cases.pdf', mime='application/pdf')
elif download_format=='JSON': st.download_button( label="Download JSON", data=st.session_state.answer, file_name='test_cases.json', mime='application/json')


