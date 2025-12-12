from langchain_community.chat_models import ChatOllama
import streamlit as st
from langchain_core.prompts import PromptTemplate


llm = ChatOllama(model="llama3.2",verbose=True)
prompt_template = PromptTemplate(
                input_variables = ["city","month","language","budget"],
                template=
                """
                Welcome to the {city} guide!
                If you are visiting in {month}, here's what you can do:
                1. Must visit attractions.
                2. Local cuisine you must try.
                3. Useful pharases in {language}.
                4. Tips for traveling on a {budget} budget.

                Enjoy your trip!
                """)

st.title("Travel Guide App")

city = st.text_input("Enter City:")
month = st.text_input("Enter month:")
language = st.text_input("Enter language:")
budget = st.selectbox("Travel Budget",["Low","Medium","High"])

chain = prompt_template | llm

if city and month and language and budget:
    response = chain.invoke({
        "city":city,
        "month":month,
        "language":language,
        "budget" :budget
    })
    st.write(response.content)
    