# KwonFreqTrade paper trading

This is an unvalidated research baseline, not a live trading system. No API keys or deposits are required. Install Docker Desktop with Compose, then clone this branch and run from the repository root.

```powershell
docker compose -f docker-compose.paper.yml pull
docker compose -f docker-compose.paper.yml run --rm freqtrade show-config --config /freqtrade/kwon-paper.json
docker compose -f docker-compose.paper.yml run --rm freqtrade list-strategies --userdir /freqtrade/user_data
docker compose -f docker-compose.paper.yml run --rm freqtrade download-data --config /freqtrade/kwon-paper.json --timeframes 15m --days 180
docker compose -f docker-compose.paper.yml run --rm freqtrade backtesting --config /freqtrade/kwon-paper.json --strategy KwonPaperStrategy --enable-protections
docker compose -f docker-compose.paper.yml up -d
docker compose -f docker-compose.paper.yml logs -f
```

Kraken public OHLC endpoints may limit historical candle retrieval; use supported historical trade downloads or trusted historical data if necessary. Confirm actual date coverage before interpreting backtests. Check the resolved config shows dry_run true and spot mode, and confirm the strategy loads. Do not proceed if either fails. Stop with `docker compose -f docker-compose.paper.yml down`. The paper database remains in user_data. Do not add credentials or use the generic compose file for this launch.

The compose file uses the upstream stable image, not a build of this develop branch. Record the image digest/version for reproducibility and verify compatibility. Paper fills can differ from actual fills; fees, slippage, liquidity and outages affect results. Record closed trades, net P&L, drawdown, fees, trade count and comparison with buy-and-hold. Require out-of-sample backtesting, lookahead and recursive analysis, and at least 30 days of paper observations before considering any further review. No guarantee of profit.
