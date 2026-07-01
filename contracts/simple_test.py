# v0.2.16
# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }

from genlayer import *


class SimpleTest(gl.Contract):
    result: str
    counter: u256

    def __init__(self):
        self.result = "not started"
        self.counter = u256(0)

    @gl.public.view
    def get_result(self) -> str:
        return self.result

    @gl.public.view
    def get_counter(self) -> u256:
        return self.counter

    @gl.public.write
    def test_llm(self) -> str:
        """Test basic LLM call"""
        r = gl.get_web_completion("Say hello in exactly 5 words.")
        self.result = r
        self.counter = self.counter + u256(1)
        return r

    @gl.public.write
    def test_web(self) -> str:
        """Test web fetch"""
        try:
            data = gl.web.read_url("https://httpbin.org/ip")
            self.result = data[:200]
        except Exception as e:
            self.result = f"Error: {str(e)[:200]}"
        self.counter = self.counter + u256(1)
        return self.result
