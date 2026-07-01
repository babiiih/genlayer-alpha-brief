# v0.2.16
# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }

from genlayer import *
import json


class DailyAlphaBrief(gl.Contract):
    """AI Daily Alpha Brief - Crypto news & sentiment on-chain"""
    owner: Address
    total_briefs: u256
    latest_brief: str
    latest_sentiment: str
    history: DynArray[str]
    tip_pool: u256

    def __init__(self):
        self.owner = gl.message.sender_address
        self.total_briefs = u256(0)
        self.latest_brief = "No brief generated yet."
        self.latest_sentiment = "neutral"
        # history auto-initializes to []
        self.tip_pool = u256(0)

    @gl.public.view
    def get_owner(self) -> Address:
        return self.owner

    @gl.public.view
    def get_total_briefs(self) -> u256:
        return self.total_briefs

    @gl.public.view
    def get_latest_brief(self) -> str:
        return self.latest_brief

    @gl.public.view
    def get_latest_sentiment(self) -> str:
        return self.latest_sentiment

    @gl.public.view
    def get_tip_pool(self) -> u256:
        return self.tip_pool

    @gl.public.view
    def get_history_count(self) -> u256:
        return u256(len(self.history))

    @gl.public.view
    def get_brief_by_index(self, index: u256) -> str:
        idx = int(index)
        if idx < 0 or idx >= len(self.history):
            raise gl.vm.UserError("index out of bounds")
        return self.history[idx]

    @gl.public.write
    def generate_brief(self) -> str:
        # Fetch top crypto news
        try:
            raw = gl.web.read_url("https://cryptopanic.com/api/v1/posts/?auth_token=free&public=true&kind=news&regions=en")
            news_data = json.loads(raw)
            articles = news_data.get("results", [])[:10]
        except Exception:
            articles = []

        # Build context from news
        news_context = ""
        for i, art in enumerate(articles):
            title = art.get("title", "N/A")
            source = art.get("source", {}).get("title", "Unknown")
            news_context += f"{i+1}. [{source}] {title}\n"

        if not news_context:
            news_context = "No recent news available. Use general market knowledge."

        # Generate AI brief using LLM consensus (non-deterministic)
        def leader_fn():
            prompt = f"""You are a crypto analyst. Based on these recent headlines, generate a DAILY ALPHA BRIEF:

{news_context}

Format:
DAILY ALPHA BRIEF
Date: [today]
MARKET SENTIMENT: [BULLISH/BEARISH/NEUTRAL]
TOP STORIES:
- [headline 1] - [1 line analysis]
- [headline 2] - [1 line analysis]
- [headline 3] - [1 line analysis]
NARRATIVE TRACKING:
- [trending narrative 1]
- [trending narrative 2]
ALPHA PICKS:
- [actionable insight 1]
- [actionable insight 2]
RISK ALERTS:
- [risk 1]

Keep it punchy. No fluff. Maximum 500 words."""
            return gl.nondet.exec_prompt(prompt)

        def validator_fn(leader_result) -> bool:
            if not isinstance(leader_result, gl.vm.Return):
                return False
            # Check that it's a non-empty string with reasonable length
            val = leader_result.calldata
            return isinstance(val, str) and len(val) > 50

        brief = gl.vm.run_nondet_unsafe(leader_fn, validator_fn)

        # Determine sentiment (non-deterministic)
        def sentiment_leader():
            prompt = f"""Based on these crypto news headlines, respond with ONLY one word: BULLISH, BEARISH, or NEUTRAL.

{news_context}"""
            return gl.nondet.exec_prompt(prompt).strip().upper()

        def sentiment_validator(leader_result) -> bool:
            if not isinstance(leader_result, gl.vm.Return):
                return False
            val = leader_result.calldata
            return val in ("BULLISH", "BEARISH", "NEUTRAL")

        sentiment = gl.vm.run_nondet_unsafe(sentiment_leader, sentiment_validator)
        if sentiment not in ("BULLISH", "BEARISH", "NEUTRAL"):
            sentiment = "NEUTRAL"

        # Store
        self.latest_brief = brief
        self.latest_sentiment = sentiment
        self.total_briefs = self.total_briefs + u256(1)
        self.history.append(brief)

        return brief

    @gl.public.write
    def analyze_token(self, token: str) -> str:
        """Deep dive analysis on a specific token"""
        def leader_fn():
            prompt = f"""You are a crypto analyst. Provide a QUICK ALPHA ANALYSIS for the token/coin: {token}

Include:
TOKEN: {token}
Current sentiment: [BULLISH/BEARISH/NEUTRAL]
Key developments: [2-3 bullet points]
Price action outlook: [short term]
Risk level: [LOW/MEDIUM/HIGH]
Verdict: [1-2 sentences]

Be concise and actionable. Max 300 words."""
            return gl.nondet.exec_prompt(prompt)

        def validator_fn(leader_result) -> bool:
            if not isinstance(leader_result, gl.vm.Return):
                return False
            val = leader_result.calldata
            return isinstance(val, str) and len(val) > 30

        analysis = gl.vm.run_nondet_unsafe(leader_fn, validator_fn)
        return analysis

    @gl.public.write.payable
    def tip(self) -> None:
        v = gl.message.value
        if v == u256(0):
            raise gl.vm.UserError("send some GEN to tip")
        self.tip_pool = self.tip_pool + v

    @gl.public.write
    def withdraw_tips(self) -> None:
        if gl.message.sender_address != self.owner:
            raise gl.vm.UserError("only owner can withdraw")
        amount = self.tip_pool
        if amount == u256(0):
            raise gl.vm.UserError("no tips to withdraw")
        self.tip_pool = u256(0)
        gl.message.sender_address.transfer(amount)
