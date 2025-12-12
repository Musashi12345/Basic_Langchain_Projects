from langchain_community.chat_models import ChatOllama
import streamlit as st
from langchain_core.prompts import PromptTemplate

llm = ChatOllama(model="gemma:2b",verdose = True)

prompt_template = PromptTemplate(
                    input_variables = ["company","position","strength","weakness"],
                    template="""
                    You are a career coach. Provide a tailored interview tips for the position of {position} at {company}
                    Highlight your strenghts in {strength} and preapre for questions about your weaknesses such as {weakness}.                    
                    """)

st.title("Interview Tips Generator")

company = st.text_input("Enter company name:")
position = st.text_input("Enter position title:")
strength = st.text_area("Your strenghts:",height=100)
weakness = st.text_area("Your Weakness",height=100)

if company and position  and strength and weakness:
    response = llm.invoke(prompt_template.format(company=company,position=position,strength=strength,weakness=weakness))
    st.write(response.content)