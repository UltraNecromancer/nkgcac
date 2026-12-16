> 📡 **free trading signals — daily picks** · [open →](https://194-242-56-10.sslip.io/m/gh)

# Kernal Cipher

A custom TradingView indicator suite (Pine Script v6) for discretionary momentum trading. It combines signal detection, trend regime, and risk overlays in one chart.

This is an independent personal project. Not financial advice.

## The scripts

| File | What it is |
|---|---|
| `Kernal-Cipher.pine` | **Kernal Cipher** — the all-in-one overlay indicator |
| `Kernal-Cipher-Strategy.pine` | **Kernal Cipher Strategy** — backtest reference (same engine, strategy exits) |

**Kernal Cipher** (overlay) includes:

- Signal diamonds labeled **BO** (breakout), **REV** (reversal), and **CONT** (continuation)
- Chase-blocked "ghost" signals, so late entries stay visible but untradable
- A contract strip plus six built-in alerts
- A 7-component **Fear/Greed gauge** with FG-block and VIX-calm-longs gates
- Rolling beta against benchmarks, plus white-candle / black-mirror markers (visual only)

**Kernal Cipher Strategy** uses the same confirmed-bar engine as the indicator. Entries occur at the next bar's open, and exits use an adaptive ATR stop (0.75× intraday / 2× daily). Same logic, measurable results.

### Defaults

Backtested in-sample (26 daily symbols, 2020–2026): long/short threshold **10** (shorts kept on — improve short identification, don't remove it), benchmark prefixes `AMEX:SPY`, `NASDAQ:QQQ`, `TVC:VIX`, `AMEX:HYG`, `AMEX:IEF`.

## Status

⚠️ **Work in progress.** Both scripts currently throw an unresolved `invalid symbol` runtime error on TradingView — under investigation, no blind fixes. Older three-script iterations (`KC1`/`KC2`/`KC3`) are preserved in `archive/` for reference. `tools/pine_check.py` is a local sanity checker.

## Usage

1. Open TradingView's Pine Editor, paste in `Kernal-Cipher.pine`, and click **Add to chart**.
2. Repeat with `Kernal-Cipher-Strategy.pine` to view the backtest reference.
3. Recreate alerts under the `KC`-family alert names (renames require rebuilding TradingView alerts).

## License

MIT — see [LICENSE](LICENSE).

---

### 📡 Daily signals

- free trading signals — daily picks → https://194-242-56-10.sslip.io/m/gh
- [Get the picks →](https://194-242-56-10.sslip.io/m/gh)
