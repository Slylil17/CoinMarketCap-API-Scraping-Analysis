# CoinMarketCap ETL & Analysis Dashboard

An end-to-end data engineering and analytics pipeline that extracts, transforms, and loads (ETL) real-time cryptocurrency data from the CoinMarketCap API into a PostgreSQL database, with automated daily updates and a comprehensive PowerBI dashboard for market analysis.

![Dashboard Preview](live_cmc_analysis_dashboard_1_btc.png)

## 🚀 Features

- **Automated ETL Pipeline**: Extracts data for the top 50 cryptocurrencies every 24 hours.
- **Relational Data Storage**: Directly pushes cleaned and structured data to a PostgreSQL server using SQLAlchemy.
- **Custom Logging**: Tracks each execution run number and timestamp for monitoring pipeline health.
- **Supply Health Analysis**: Categorizes coins as "Deflationary" or "Inflationary" using custom SQL logic.
- **Interactive Visualizations**: A multi-page PowerBI dashboard for deep-diving into market trends, supply health, and dominance.

## 🛠️ Tech Stack

- **Language**: Python 3.13
- **Libraries**: Pandas, Requests, SQLAlchemy, Psycopg2, Dotenv
- **Database**: PostgreSQL
- **Visualization**: PowerBI
- **Automation**: Windows Task Scheduler & Batch Scripting

## 🏗️ Architecture

1.  **Extraction**: Python script `main.py` fetches the latest listings for the top 50 coins from CoinMarketCap API.
2.  **Transformation**: Data is normalized using Pandas, selecting key metrics like price, market cap, volume, and supply.
3.  **Loading**: SQLAlchemy handles the database connection and appends the new data to the `cmc_data.crypto_data` table.
4.  **Automation**: A `.cmd` script handles the virtual environment activation and script execution, scheduled to run daily at **22:00**.

## 📊 Dashboard Insights

The PowerBI dashboard provides a high-level overview and granular details:

- **KPI Ribbon**: Latest data pull time, Total Market Cap, and Top Gainer/Loser (24h).
- **Market Sentiment**: A 24h price change plot across the top 50 coins.
- **Supply Analysis**: 
    - **Market Occupancy**: A pie chart differentiating "Deflationary" (fixed max supply) vs "Inflationary" (no max supply) coins.
    - **Supply Health Gauge**: Compares `total_supply` against `max_supply` for individual coins.
- **Market Dominance**: A log-scale treemap showing market cap dominance by symbol.
- **Historical Trends**: Price trend analysis as more data points are collected over time.
- **Coin-Specific Filters**: Drill down into supply health and price trends for any selected coin.

## ⚙️ Setup & Installation

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/yourusername/CoinMarketCap-API-Scraping.git
    cd CoinMarketCap-API-Scraping
    ```

2.  **Environment Variables**:
    Create a `.env` file in the root directory and add your CoinMarketCap API key:
    ```env
    API_KEY=your_api_key_here
    ```

3.  **Database Configuration**:
    Update the `db_url` in `main.py` with your PostgreSQL credentials:
    ```python
    db_url = 'postgresql://username:password@localhost:5432/your_database'
    ```

4.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

5.  **Automation**:
    Configure Windows Task Scheduler to run `automation_script.cmd` daily at 22:00.

## 📝 SQL Logic for Supply Type

The "Inflationary" vs "Deflationary" categorization is handled via a SQL `CASE` statement:

```sql
SELECT 
    symbol,
    CASE 
        WHEN max_supply IS NULL THEN 'Inflationary' 
        ELSE 'Deflationary' 
    END as coin_type
FROM cmc_data.crypto_data;
```

---
*Developed for real-time crypto market monitoring and analysis.*
