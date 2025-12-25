
import yfinance as yf
from fastmcp import FastMCP

mcp = FastMCP('yfinance MCP server')


@mcp.tool
# def get_current_stock_price(ticker: str) -> float:
#     '''
#     retrona um valor atual de uma ação com base
#     no código do ticker da empresa.
#     '''
#     data = yf.Ticker(ticker)
#     return print(data.fast_info.get('last_price'))
# get_current_stock_price('AAPL')
def get_current_stock_price(ticker: str) -> float:
    """
    Retorna o valor atual de uma ação com base no código do ticker da empresa.
    """
    ticker_obj = yf.Ticker(ticker.upper())
    last_price = ticker_obj.fast_info.get('last_price')
    if last_price is not None:
        return last_price

    # Fallback se last_price for None (ex: fora do horário de mercado)
    history = ticker_obj.history(period="1d")
    print(history)
    if not history.empty:
        return history['Close'].iloc[-1]

    raise ValueError(f"Não foi possível obter o preço para o ticker {ticker}")


@mcp.tool
def get_history_stock_price(ticker: str, period: str) -> dict:
    '''
    Retorna historico do valro de uma ação com base no periodo.

    Docstring para get_history_stock_price
    :param ticker: Descrição
    :type ticker: str
    :param period: Descrição
    :type period: str
        | valid periodos : 1d,5d,1mo,3mo,6mo,1y,2y,5y,10y,ytd,max
        | defult: 1mo
        | Can combine with start/end e.g. end = start + periodo

    :return: Descrição
    :rtype: dict

    '''

    data = yf.Ticker(ticker.upper())
    return data.history(period=period).to_dict()


@mcp.tool
def get_ticker_info(ticker: str) -> dict:
    '''
    Retorna dados completos de emptrsa com base no código da empresa.

    Docstring para get_ticker_info
    
    :param ticker: Descrição
    :type ticker: str
    :return: Descrição
    :rtype: dict
    '''
    data = yf.Ticker(ticker.upper())
    return data.info




if __name__ == '__main__':
    mcp.run()