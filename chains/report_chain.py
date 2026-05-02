from langchain_google_genai import ChatGoogleGenerativeAI 
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")


parser = StrOutputParser()

prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a senior equity research analyst at Goldman Sachs.
     Write a concise investment report with:
     1. Company Snapshot
     2. Technical Overview  
     3. News Sentiment Summary
     4. Risk Factors
     5. Analyst Verdict: BUY / HOLD / SELL with reasoning"""),
    ("human", """
     Stock Analysis: {stock_analysis}
     News Sentiment: {sentiment_analysis}
     Generate full investment report for: {ticker}
     """)
])

report_chain = prompt | llm | parser