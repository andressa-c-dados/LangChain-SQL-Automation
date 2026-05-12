import os 
import urllib.parse  
from dotenv import load_dotenv, find_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.utilities import SQLDatabase

from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import ChatOpenAI

# carregar as variáveis de ambiente 
load_dotenv(find_dotenv())

OPENAI_KEY = os.environ['OPENAI_API_KEY']
DB_PASSWORD = os.environ['DB_PASSWORD']


template = """
Based on the table below, write a SQL query that would answer the user's question.
{schema}

Question: {question}
SQL Query
"""
prompt = ChatPromptTemplate.from_template(template)
prompt.format(schema = "my schema", question = "How many users are there?")


# Isso codifica os caracteres especiais da senha para o formato que o banco entende
password_encoded = urllib.parse.quote_plus(DB_PASSWORD)

# Use a senha codificada na string de conexão
db_uri = f'mysql+pymysql://root:{password_encoded}@localhost:3306/chinook'
db = SQLDatabase.from_uri(db_uri)


def get_schema(_):
    return db.get_table_info()
llm = ChatOpenAI()

sql_chain = (
    RunnablePassthrough.assign(schema = get_schema) 
    | prompt 
    | llm.bind(stop="\nSQL Result:")
    | StrOutputParser()

)

sql_chain.invoke({"question": "How many artists are there?"})