##pandas time series: parse dates, resample, rolling averages, time-based filtering on a stock or weather dataset
import pandas as pd
import numpy as np
stock_data = {
    'Date': ['2023-01-01', '2023-01-02', '2023-01-03', '2023-01-04', '2023-01-05'],
    'Close': [100, 102, 101, 103, 105]
}
df_stock = pd.DataFrame(stock_data)
df_stock['Date'] = pd.to_datetime(df_stock['Date'])
df_stock.set_index('Date', inplace=True)

#df = pd.read_csv('data.csv', parse_dates=['Date'], index_col='Date')

jan_2 = df_stock.loc['2023-01-02']
subset = df_stock.loc['2023-01-02':'2023-01-04']
jan_data = df_stock.loc['2023-01']

#RESAMPLING
rng = pd.date_range('2023-01-01', periods=100, freq='H')
ts = pd.DataFrame({'Temperature': np.random.randn(len(rng))}, index=rng)

daily_avg = ts.resample('D').mean()

weekly_max = df_stock['Close'].resample('W').max()

hourly_filled = daily_avg.resample('H').ffill()

# Rolling Averages 
df_stock['3Day_Rolling'] = df_stock['Close'].rolling(window=3).mean()

ts['3Hour_Rolling'] = ts['Temperature'].rolling(window=3).mean()
