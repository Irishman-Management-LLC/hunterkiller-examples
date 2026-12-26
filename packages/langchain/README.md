# Hunter Killer for LangChain

Read liquidation walls with the snapshot age and the source record intact.
Docs: https://hunterkiller.io/for-agents. Free data is 2 hours behind on six coins.
This tool never places an order.

The package is not on PyPI. From the root of a clone of this repository:

```sh
pip install './packages/langchain[langchain]'
```

```python
from hunterkiller_langchain import create_levels_tool
print(create_levels_tool().invoke({"symbol": "BTCUSDT"}))
```

For live data, pass `key=...` to the factory in your application: a Bot API key, or
a free key with prepaid credits. [Prices and terms](../../README.md#live-data-and-what-it-costs).
Keys never appear in the model tool schema. Calls time out after 15 seconds, do not retry,
and raise on HTTP errors, including 401, 402 and 429. No cached or invented
ladder replaces a failure. Read `tier`, `delay_sec`, `as_of_iso`, `age_sec`,
`truth` and `record` before using any value. This is descriptive data, not advice.

[Tool API](https://docs.langchain.com/oss/python/langchain/tools).
