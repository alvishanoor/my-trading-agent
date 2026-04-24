# 🤖 AI Trading Agent — Binance Futures Testnet

An AI-powered trading agent built for Binance Futures Testnet.
Supports Market & Limit orders with intelligent signal generation.

## Tech Stack
- Python 3.x
- python-binance
- Typer (CLI)
- Rich (UI)
- python-dotenv

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/my-trading-agent
cd my-trading-agent
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Setup environment
```bash
cp .env.example .env
# Add your Binance Testnet API keys in .env
```

### 4. Run the agent
```bash
# Check balance
python cli.py balance

# Analyze market
python cli.py analyze BTCUSDT

# Place Market order
python cli.py order --side BUY --order-type MARKET --quantity 0.001

# Place Limit order
python cli.py order --side BUY --order-type LIMIT --quantity 0.001 --price 50000

# View open orders
python cli.py open-orders BTCUSDT
```

## Project Structure