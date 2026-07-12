import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots


def fetch_and_prepare_data(ticker, start_date, end_date):
    df = yf.download(ticker, start=start_date, end=end_date)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df['SMA_50'] = df['Close'].rolling(window=50).mean()
    df['SMA_200'] = df['Close'].rolling(window=200).mean()
    return df

ticker_symbol = "AAPL"
stock_data = fetch_and_prepare_data(ticker_symbol, "2026-06-01", "2026-07-10")

fig = make_subplots(
    rows=2, cols=1, 
    shared_xaxes=True, 
    vertical_spacing=0.05, 
    subplot_titles=(f'{ticker_symbol} Candlestick & Moving Averages', 'Trading Volume'),
    row_width=[0.3, 0.7])
fig.add_trace(
    go.Candlestick(
        x=stock_data.index,
        open=stock_data['Open'],
        high=stock_data['High'],
        low=stock_data['Low'],
        close=stock_data['Close'],
        name='Candlestick'
    ),
    row=1, col=1
)
fig.add_trace(
    go.Scatter(x=stock_data.index, y=stock_data['SMA_50'], name='50-day SMA', line=dict(color='orange', width=1.5)),
    row=1, col=1
)

fig.add_trace(
    go.Scatter(x=stock_data.index, y=stock_data['SMA_200'], name='200-day SMA', line=dict(color='red', width=2)),
    row=1, col=1
)

colors = ['green' if close >= open else 'red' for open, close in zip(stock_data['Open'], stock_data['Close'])]

fig.add_trace(
    go.Bar(
        x=stock_data.index, 
        y=stock_data['Volume'], 
        name='Volume',
        marker_color=colors,
        opacity=0.8
    ),
    row=2, col=1
)
fig.update_layout(
    title=f'Time-Series Stock Analysis for {ticker_symbol}',
    yaxis_title='Stock Price ($)',
    yaxis2_title='Volume',
    xaxis_rangeslider_visible=False,
    template='plotly_white',
    hovermode='x unified',
    width=1100,
    height=700
)

fig.show()
