# 🧠 DailyAlphaBrief — AI-Powered Crypto Intelligence Contract

An **Intelligent Contract** on [GenLayer](https://genlayer.com) that uses native LLM capabilities to generate daily crypto market intelligence briefs with real-time sentiment analysis.

## ✨ Features

| Function | Description |
|---|---|
| `generate_brief()` | AI-powered daily crypto brief with market analysis, sentiment (BULLISH/BEARISH/NEUTRAL), and alpha picks |
| `analyze_token(token)` | Deep dive analysis of individual tokens — price drivers, outlook, risk assessment |
| `tip()` | Accept GEN tips from satisfied readers |
| `withdraw_tips()` | Owner tip withdrawal |

## 🏗️ Technical Implementation

- **Storage**: Python `list()` for GenVM-compatible DynArray storage
- **LLM Calls**: `gl.nondet.exec_prompt()` wrapped in `gl.vm.run_nondet_unsafe()` for non-deterministic execution
- **Web Access**: `gl.web.read_url()` for real-time market data
- **Consensus**: 5 validators agree on LLM output quality via Optimistic Democracy

## 🚀 Deployed Contracts

| Network | Address | Status |
|---|---|---|
| **Bradbury Testnet** | [`0x3F3d16DCaA66C608846f45072a635E850F119d54`](https://explorer-bradbury.genlayer.com/address/0x3F3d16DCaA66C608846f45072a635E850F119d54) | ✅ Live (5/5 AGREE) |
| **Studionet** | `0x94f5ce23103059E6F3f15d32f46A6ae837CDAd87` | ✅ Live (gasless) |

## 📊 First On-Chain Brief

```
DAILY ALPHA BRIEF
- BTC Holds ~$34k Amid ETF Decision Window
- Fed "Higher for Longer" Rhetoric Weighs on Macro
- Layer 2 & DeFi Activity Defies Broader Slump

ALPHA PICKS:
- Monitor BTC ETF Tickers
- Contrarian Long on High-Beta Alts Post-Pullback

RISK: ETF "Sell-the-News" Event
Sentiment: NEUTRAL
```

## 🛠️ How It Works

```python
# Generate a new daily brief
contract.generate_brief()

# Read the latest brief
brief = contract.get_latest_brief()
print(brief["content"])   # AI-generated market analysis
print(brief["sentiment"]) # BULLISH / BEARISH / NEUTRAL

# Analyze a specific token
analysis = contract.analyze_token("ETH")
```

## 📝 Contract Source

See [`contracts/alpha_brief.py`](contracts/alpha_brief.py)

## 📜 License

MIT
