import os
from langchain_community.chat_models import ChatOllama
import streamlit as st
from langchain_core.prompts import PromptTemplate



OPENAI_API_KEY= os.getenv("OPENAI_API_KEY")  
llm = ChatOllama(model = "gemma:2b",verbose=True)
prompt_template = PromptTemplate(
    input_variables = ["country","no_of_paras","language"],
    template = """You are an expert in traditional cuisine. You provide information about specific dish from a specific country.
    Answer the question: what is the traditional cuisine of {country}?
    Answer in {no_of_paras} short paragraphs in this {language} only
    """
)
st.title("Cuisine Info")

country  = st.text_input("Enter the country:")
no_of_paras  = st.number_input("Enter the number of paras:",min_value=1,max_value=5)
language  = st.text_input("Enter the language:")

if country:
    response = llm.invoke(prompt_template.format(country=country,no_of_paras=no_of_paras,language=language))
    st.write(response.content)