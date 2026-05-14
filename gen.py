from google import genai 
import re 
client = genai.Client(api_key = "AIzaSyAqxicX567ZlzgH8dzvonK5RET8ZM_N1Ik")
question = input('Enter the todays concept: \n')
prompt = f"""

Acts as an student 
Explain the question {question} in detail manner include :
1.Definition with simple words 
2.Give one the real world anology which describes the definition in 9-10 lines 
3.Give simple real world example currently it applies 
4.give 2 applications 
5.List 4  advantages and 2 advantages and 2 disadvantages 
 
"""
response = client.models.generate_content(
        model = 'gemini-2.5-flash',
        contents = prompt
)
print(response.text)

