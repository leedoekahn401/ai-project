# %%
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
import json
from IPython.display import Markdown,display

# %%
load_dotenv(override = True)
gemini_api_key = os.getenv('GEMINI_API_KEY')
if(not gemini_api_key): 
    print('No api key')
else:
    print('Api key found')


# %%
client = genai.Client(api_key=gemini_api_key)
model = 'gemini-2.5-flash'

# %%
broad_topic = "8th Grade Physics"
message = f"Give me 3 smaller topic on the topic {broad_topic}.Answer in the format of 'Topic A,Topic B,Topic C'. Answer with no explaination, no markdown, only the topics, no newline"
response1 = client.models.generate_content(
    model = model,
    contents = message
)


# %%

topics = response1.text.split(',')
prompt = f"""You are a teacher, making a test for students on {', '.join(topics)}.
Make a 10-question multiple choice test, ranging in level from easy to hard.
Output the test strictly in the following JSON array format:
[
    {{
        "question": "Question text goes here",
        "options": ["option 1", "option 2", "option 3", "option 4"],
        "answer": "the correct option"
    }}
]

Give me plain text with no explanation, no introduction, and no markdown formatting (do not wrap it in ```json blocks). Output the raw JSON only.
"""
response2 = client.models.generate_content(
    model = model,
    contents = prompt
)


# %%
questions_data = json.loads(response2.text)
questions_data


# %%
evalutate_prompt = f"""
You are checking for mistake in a set of questions in form of json. Check for false wording, false in knowledge, misleading question, wrong answer, irrelevances. 
Please give the index of the false questions as a list of json:
[
    {{
        "index": 1,
        "description": "Why it was wrong" 
    }}

]
This is the set of question:
{questions_data}
Answer with no explaination or introduction give plain json to me 
If no question is wrong give only []
"""
response3 = client.models.generate_content(
    model = model,
    contents = evalutate_prompt
)

false_questions = json.loads(response3.text)

# %%
false_questions

# %%


# %%



