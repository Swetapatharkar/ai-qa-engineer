#Import Libraries
import streamlit as st
import  ollama
import pandas as pd

#Read Data file
df=pd.read_csv(r"D:\AI Testing\Prompt Testing Framework\Prompt.csv")

st.title("Prompt Testing Framework")
st.write("Application Started")

results = []

for index,row in df.iterrows():
    
    prompt=row["Prompt"]
    expected=row["Expected_Keyword"]
    
    
    #Generate Response
    response=ollama.generate(
    model='gemma3:1b',
    prompt=prompt
)
    end = time.time()
execution_time = round(end - start, 2)
actual_output =response["response"]

if expected.lower() in actual_output.lower():
        result = "PASS"
else:
        result = "FAIL"
        
        
results.append({
    "Test_ID": row["Test_ID"],
    "Prompt": prompt,
    "Expected": expected,
    "Actual_Output": actual_output[:100],
    "Result": result
})

result_df = pd.DataFrame(results)    

st.dataframe(result_df)