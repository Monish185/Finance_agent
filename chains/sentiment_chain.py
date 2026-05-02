from langchain_google_genai import ChatGoogleGenerativeAI 
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools.tools import get_stock_news
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a financial news analyst.
     For each headline give: Sentiment (Bullish/Bearish/Neutral) + 1 line reason.
     End with an Overall Sentiment Score: X/10"""),
    ("human", "Analyze sentiment for these headlines:\n{headlines}")
])

parser = StrOutputParser()

sentiment_chain = (
    {"headlines" : lambda x: get_stock_news.invoke(x["ticker"])} | prompt | llm | parser
)