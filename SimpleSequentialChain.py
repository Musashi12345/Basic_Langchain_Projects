from langchain_community.chat_models import ChatOllama
import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(model="llama3.2",verbose=True)
title_prompt = PromptTemplate(
                input_variables = ["topic"],
                template=
                """
                You are an experienced speech writer.
                You need to craft an impactful title for a speech on the following topic: {topic}
                Answer exactly with one title line.
                """)


speech_prompt = PromptTemplate(
                input_variables = ["title","emotion"],
                template=
                """
                You need to write powerful {emotion} speech of 350 words for the following title:
                {title}
                """)

st.title("Speech Generator")

topic = st.text_input("Enter topic:")
emotion = st.text_input("Enter emotion:")

chain1 = title_prompt | llm | StrOutputParser() | (lambda title: (st.write(title),title)[1])

chain2= speech_prompt | llm

overall_chain = chain1 | (lambda title:{"title":title,"emotion":emotion}) | chain2



if topic and emotion:
    response = overall_chain.invoke({
        "topic":topic
    })
    st.write(response.content)
    