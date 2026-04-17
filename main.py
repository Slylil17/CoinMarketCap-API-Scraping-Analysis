from requests import Request, Session
from requests.exceptions import ConnectionError, Timeout, TooManyRedirects
import json
import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
db_url = 'postgresql://postgres:postgres@localhost:5432/postgres'
engine = create_engine(db_url)

def get_next_run_no(log_file):
  if not os.path.exists(log_file):
    return 1
  try:
    with open(log_file, 'r') as f:
      last_line = f.readlines()[-1]
      parts = last_line.split()
      last_no = int(parts[1])
      return last_no + 1
  except Exception as e:
    print(f'Error Returning Last Line, {e}')
    return 1


def api_runner():
  url = 'https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest'
  parameters = {
    'start':'1',
    'limit':'50',
    'convert':'USD'
  }
  headers = {
    'Accepts': 'application/json',
    'X-CMC_PRO_API_KEY': os.getenv('API_KEY'),
  }

  session = Session()
  session.headers.update(headers)

  try:
    response = session.get(url, params=parameters)
    data = json.loads(response.text)
    df = pd.json_normalize(data['data'])
    df = df[['name', 'symbol', 'total_supply', 'max_supply', 'date_added', 'quote.USD.price', 'quote.USD.volume_24h',
             'quote.USD.volume_change_24h', 'quote.USD.percent_change_1h', 'quote.USD.percent_change_24h', 'quote.USD.percent_change_7d',
             'quote.USD.percent_change_30d', 'quote.USD.percent_change_60d', 'quote.USD.percent_change_90d', 'quote.USD.market_cap']]
    df.columns = ['name', 'symbol', 'total_supply', 'max_supply', 'date_added', 'price', 'volume_24h', 'volume_change_24h',
                  'percent_change_1h', 'percent_change_24h', 'percent_change_7d', 'percent_change_30d', 'percent_change_60d',
                  'percent_change_90d', 'market_cap']
    df['timestamp'] = datetime.now()
    print("Data Extraction Successful")
    df.to_sql(
      'crypto_data', con=engine, if_exists='append', index=False, schema= 'cmc_data'
    )
    print("Data Transfer Successful")
  except (ConnectionError, Timeout, TooManyRedirects) as e:
    print(e)

  next_run = get_next_run_no('api_runner_log.txt')
  now = datetime.now().strftime('%d-%m-%Y %H:%M:%S')

  with open('api_runner_log.txt', 'a') as f:
    f.write(f'Run {next_run} Time: {now}\n')
  print(f'Successfully Logged Run {next_run}')


if __name__ == '__main__':
  api_runner()