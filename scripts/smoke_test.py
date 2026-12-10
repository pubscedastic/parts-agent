import asyncio, os
from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage

async def main():
    assert os.environ.get("ANTHROPIC_API_KEY"), "API key not loaded from .env"
    opts = ClaudeAgentOptions(model="claude-haiku-5-5", max_turns=1,
                              allowed_tools=[], permission_mode="dontAsk")
    async for m in query(prompt="Reply with the single word OK.", options=opts):
        if isinstance(m, ResultMessage):
            print("Result:", m.result, "| cost USD:", m.total_cost_usd)

asyncio.run(main())
