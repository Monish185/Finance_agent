from chains.report_chain import report_chain
from chains.sentiment_chain import sentiment_chain
from chains.stock_chain import stock_chain
from langchain_core.runnables import RunnableParallel,RunnableLambda

def analyze_stock(ticker: str) -> str:
    ticker = ticker.upper()
    
    par_chain = RunnableParallel(
        stock_analysis=stock_chain,
        sentiment_analysis=sentiment_chain
    )
    
    add_ticker = RunnableLambda(
        lambda x: {
            "stock_analysis": x["stock_analysis"],
            "sentiment_analysis": x["sentiment_analysis"],
            "ticker": ticker
        }
    )
    
    chain = par_chain | add_ticker |report_chain
    
    report = chain.invoke({"ticker": ticker})
    
    return report

# if __name__ == "__main__":
#     print(analyze_stock("AAPL"))