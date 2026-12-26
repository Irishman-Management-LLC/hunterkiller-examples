# Hunter Killer for Composio

Liquidation walls as a Composio tool. Docs: https://hunterkiller.io/for-agents

The package is not on PyPI. It needs the LangChain package of this repository, so
install both from the root of a clone:

```sh
pip install ./packages/langchain ./packages/composio
```

```python
from composio import Composio
from hunterkiller_composio import create_levels_tool
client = Composio()  # Your application's Composio account configuration
session = client.create(user_id="your-user", experimental={
    "custom_tools": [create_levels_tool(client)]
})
print(session.execute("LOCAL_HUNTERKILLER_LEVELS", {"symbol": "BTCUSDT"}))
```

This is an in-process standalone tool using Composio's experimental custom tool
API. It is not a hosted listing in Composio's catalog. Composio account access is
needed for its session; the delayed Hunter Killer call needs no key. Free data is
2 hours behind on six coins. For live data, pass `key=...` to the factory: a Bot API
key, or a free key with prepaid credits.
[Prices and terms](../../README.md#live-data-and-what-it-costs). The transport
returns source fields unchanged and raises on HTTP failure. No orders or estimates.

[Composio custom tools](https://docs.composio.dev/docs/extending-sessions/custom-tools-and-toolkits).
