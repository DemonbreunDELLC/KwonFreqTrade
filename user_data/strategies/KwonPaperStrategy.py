from pandas import DataFrame
from freqtrade.strategy import IStrategy
from freqtrade.enums import RunMode
import talib.abstract as ta


class KwonPaperStrategy(IStrategy):
    """Unoptimized trend-following baseline for simulation only."""

    INTERFACE_VERSION = 3
    can_short = False
    timeframe = "15m"
    startup_candle_count = 200
    process_only_new_candles = True
    minimal_roi = {"0": 0.04, "120": 0.02, "360": 0.01}
    stoploss = -0.03
    trailing_stop = False
    position_adjustment_enable = False
    use_exit_signal = True

    def bot_start(self, **kwargs) -> None:
        if self.config.get("runmode") == RunMode.LIVE:
            raise RuntimeError("KwonPaperStrategy is not authorized for live trading")

    @property
    def protections(self):
        return [
            {"method": "CooldownPeriod", "stop_duration_candles": 4},
            {"method": "StoplossGuard", "lookback_period_candles": 96,
             "trade_limit": 2, "stop_duration_candles": 48, "only_per_pair": False},
        ]

    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe["ema_fast"] = ta.EMA(dataframe, timeperiod=20)
        dataframe["ema_slow"] = ta.EMA(dataframe, timeperiod=50)
        dataframe["rsi"] = ta.RSI(dataframe, timeperiod=14)
        return dataframe

    def populate_entry_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        signal = (
            (dataframe["ema_fast"] > dataframe["ema_slow"])
            & (dataframe["ema_fast"].shift(1) <= dataframe["ema_slow"].shift(1))
            & dataframe["rsi"].between(45, 70)
            & (dataframe["volume"] > 0)
        )
        dataframe.loc[signal, "enter_long"] = 1
        return dataframe

    def populate_exit_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        signal = (
            ((dataframe["ema_fast"] < dataframe["ema_slow"]) | (dataframe["rsi"] > 75))
            & (dataframe["volume"] > 0)
        )
        dataframe.loc[signal, "exit_long"] = 1
        return dataframe
