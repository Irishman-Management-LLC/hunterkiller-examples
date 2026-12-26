# Hunter Killer for CrewAI

Liquidation walls as a CrewAI tool. Docs: https://hunterkiller.io/for-agents

The package is not on PyPI. It needs the LangChain package of this repository, so
install both from the root of a clone:

```sh
pip install ./packages/langchain ./packages/crewai
```

```python
from hunterkiller_crewai import create_levels_tool
print(create_levels_tool().run(symbol="BTCUSDT"))
# In a crew: Agent(..., tools=[create_levels_tool()])
```

Free data is 2 hours behind on six coins. The tool returns the API JSON unchanged
as a string. Read the snapshot age, evidence labels and public record. No orders,
model calls or local estimates. HTTP errors raise; there is no automatic retry.
For live data, pass `key=...` to the factory: a Bot API key, or a free key with
prepaid credits. Keys are never model arguments.
[Prices and terms](../../README.md#live-data-and-what-it-costs).

[CrewAI tool API](https://docs.crewai.com/en/learn/create-custom-tools).
