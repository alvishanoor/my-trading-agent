import argparse
from agent.core import TradingAgent
from agent.logging_config import setup_logging

setup_logging()
agent = TradingAgent()

def main():
    parser = argparse.ArgumentParser(description='AI Trading Agent')
    subparsers = parser.add_subparsers(dest='command')

    # Balance command
    subparsers.add_parser('balance', help='Show account balance')

    # Analyze command
    analyze_parser = subparsers.add_parser('analyze', help='Get trading signal')
    analyze_parser.add_argument('--symbol', default='BTCUSDT')

    # Order command
    order_parser = subparsers.add_parser('order', help='Place an order')
    order_parser.add_argument('--symbol', default='BTCUSDT')
    order_parser.add_argument('--side', required=True, choices=['BUY', 'SELL'])
    order_parser.add_argument('--type', required=True, choices=['MARKET', 'LIMIT'])
    order_parser.add_argument('--quantity', type=float, required=True)
    order_parser.add_argument('--price', type=float, default=0.0)

    args = parser.parse_args()

    if args.command == 'balance':
        balances = agent.get_balance()
        for b in balances:
            if float(b['balance']) > 0:
                print(f"{b['asset']}: {b['balance']}")

    elif args.command == 'analyze':
        signal = agent.analyze(args.symbol)
        print(f"Symbol: {signal['symbol']}")
        print(f"Price:  ${signal['price']:,.2f}")
        print(f"Signal: {signal['signal']}")
        print(f"Confidence: {signal['confidence']}%")

    elif args.command == 'order':
        if args.type == 'MARKET':
            result = agent.execute_market_order(args.symbol, args.side, args.quantity)
        else:
            result = agent.execute_limit_order(args.symbol, args.side, args.quantity, args.price)
        print(f"Order ID: {result.get('orderId')}")
        print(f"Status:   {result.get('status')}")
        print(f"Symbol:   {result.get('symbol')}")
        print(f"Side:     {result.get('side')}")
        print(f"Qty:      {result.get('origQty')}")

    else:
        parser.print_help()

if __name__ == '__main__':
    main()