from langchain_google_genai import ChatGoogleGenerativeAI 
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools.tools import get_stock_data
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a financial data analyst. Summarize the stock data clearly."),
    ("human", "Analyze this stock data and give key takeaways:\n{stock_data}")
])

parser = StrOutputParser()

stock_chain = (
    {"stock_data" : lambda x: get_stock_data.invoke(x["ticker"])} | prompt | llm | parser
)

