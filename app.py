"""Module initial responsible for the app interface."""

import os

import streamlit as st
from dotenv import load_dotenv
from langchain_classic.agents import AgentExecutor
from langchain_community.agent_toolkits import create_sql_agent
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain_community.utilities.sql_database import SQLDatabase
from langchain_openai import ChatOpenAI
from langsmith import Client

load_dotenv()

api_key = os.getenv("API_KEY")

os.environ["OPENAI_API_KEY"] = api_key

st.set_page_config(page_title="GPT Inventory", page_icon="📦")
st.header("Inventory assistant")

model_options = ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo", "gpt-4o-mini", "gpt-4o"]

selected_model = st.sidebar.selectbox(
    label="Select the LLM model", options=model_options
)

st.sidebar.markdown("### About")
st.sidebar.markdown("This assistant query an inventory database using a GPT model")

st.write("Do questions about the inventory products, prices and repositioning.")
user_question = st.text_input("What do you want to know about the inventory?")

model = ChatOpenAI(model=selected_model, temperature=0.2)
db = SQLDatabase.from_uri(database_uri="sqlite:///estoque.db")
toolkit = SQLDatabaseToolkit(db=db, llm=model)

client = Client()
system_message = client.pull_prompt("hwchase17/react")

PROMPT = """'
Use the necessary tools to answer questions related to products inventory.
You should provide insights about products, prices, stock reposition and reports
as requested from the user.
The final answer should have a friendly view format to the user.
Always answer in protuguese.
"""

agent = create_sql_agent(llm=model, db=db, verbose=True, prefix=PROMPT)

agent_executor = AgentExecutor(agent=agent, tools=toolkit.get_tools(), verbose=True)

if st.button("Submit"):
    if user_question:
        with st.spinner("Quering database..."):
            response = agent.invoke({"input": user_question})
            st.markdown(response["output"])
    else:
        st.warning("You must add a question!")
