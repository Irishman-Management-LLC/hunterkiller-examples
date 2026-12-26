# Hunter Killer agent examples

Read modeled liquidation walls, snapshot age, evidence labels and a public record from
your own program. Docs: https://hunterkiller.io/for-agents

```sh
curl --fail-with-body --max-time 20 https://hunterkiller.io/api/v1/levels/BTCUSDT
# Or, with only Python's standard library, from a clone of this repository:
python3 examples/one_call.py BTCUSDT
```

BTC, ETH, SOL, XRP, BNB and DOGE need no key. That data is 2 hours behind. A failed
call remains an error. The strategy examples use paper orders. Live execution is
disabled. The walls are modeled from exchange open interest and liquidation history.
Descriptive data, not trading advice.

Inspect `tier`, `delay_sec`, `as_of_iso`, `age_sec`, `nearest`, `walls`, `truth` and
`record`. Keep these fields with any result you show. An empty ladder is not a trading instruction.
Calls can return 401, 403, 402, 429 or 503; errors must reach the caller.
`--probe` marks our own checks. Leave it out in your calls.

## Live data and what it costs

The same address serves every coin we cover in real time, in one of three ways. The
coins are listed at https://hunterkiller.io/api/v1/levels/symbols.

| Way | Price |
|---|---|
| Bot API key in the header `Authorization: Bearer <key>`, up to 120 calls a minute | $49 a month or $470 a year |
| Free key with prepaid credits, in the same header: one credit per coin read. Not for an MCP client | packs from $10 for 600 live reads |
| x402 payment without a key: add `?live=1` to a direct HTTP call | $0.005 per levels call in USDC on Base |

Real time means the current snapshot: new wall data arrives about every five minutes.
In a live answer `age_sec` is the time since it was worked out, and the walls in it can be
about five minutes older. Check it before you act: for a rarely read coin it can be higher.

Buy the Bot API plan at https://hunterkiller.io/pricing, which also names its number
of calls a month, then create the key, signed in, on your
[API keys page](https://hunterkiller.io/dashboard?mode=full&tab=settings&settings_section=api-access&key=new).
A free key you already have stays a free key, so use the new one. The plan renews
until you cancel. There is no free trial. All sales are final, except where required
by law or your purchase terms.

A free key alone reads the same six coins, 2 hours behind, up to 60 calls a minute.
Sign in at https://hunterkiller.io/signup, then send
`POST https://hunterkiller.io/api/keys/free` from that signed-in session. The key is
shown once. To buy credits, send `{"pack_id": "p10"}` with that key to
`POST https://hunterkiller.io/api/agents/credits/checkout`; the answer has a card
checkout link. Use that key in direct HTTP calls and with the code in this repository.
An MCP client cannot connect with a free key, with or without credits.

A Pro plan does not add API access: the API key on a Pro account is a free key and
reads the delayed feed.

API access is licensed for your own internal use. Reselling the data or passing on
the feed needs a written agreement with us: https://hunterkiller.io/legal/terms,
section 10.

## Integrations

The four packages below are not on PyPI or npm. Install them from a clone of this
repository, as each package README shows.

* `packages/langchain`: `hunterkiller-langchain`, Python transport and LangChain factory.
* `packages/crewai`: `hunterkiller-crewai`, CrewAI factory using the same transport.
* `packages/composio`: `hunterkiller-composio`, experimental standalone session tool.
* `packages/npm`: `hunterkiller-agent-tools`, Node client, LangChain factory and function definitions.
* `schemas/openai-function.json`: strict Responses API function schema. Dispatch to the read only HTTP client.
* `schemas/composio-openapi.json`: public REST definition for custom bindings, not a hosted catalog listing.
* `space`: manual Gradio ladder demo for Hugging Face Spaces.
* `examples/sdk.py` and `examples/sdk.mjs`: existing published SDK Desk Read examples.
* [`examples/freqtrade`](examples/freqtrade/README.md): the Freqtrade paper strategy and its native historical public wall proxy table.
* [`examples/hummingbot`](examples/hummingbot/README.md): the Hummingbot paper grid and its labeled historical quote model table.
* [`strategies`](strategies/README.md): shared point in time inputs, [results](strategies/RESULTS.md), costs and losses.

The wrappers call the public endpoint directly because the versions of the
existing SDKs currently on PyPI and npm do not expose `levels`. They do not
compute walls or grades. Credentials, if supplied by the application, never
appear in the model's argument schema. No payment is automatic.

## MCP

Use `https://hunterkiller.io/mcp`. Discovery, `list_symbols` and `hk_levels` need
no key for the six free coins, 2 hours behind. REST and these two tools share 60
requests per minute and 500 per UTC day per IP. Response headers state the actual
limit and quota mode. For live data send `Authorization: Bearer <key>` with a Bot API
key. Do not send a free key here, with or without prepaid credits: the server refuses
it when an MCP client connects. Use it in direct HTTP calls. MCP tool calls do not take
x402 payments.

`https://agents.hunterkiller.io/mcp` is the same server behind a Managed OAuth sign
in. Signing in there gives no live data by itself: that still takes a Bot API key in
an `x-api-key` header. `registry/server.json` is the record in the official MCP
registry and names only the first address. It is hosted metadata, not an installable
open source server implementation.

## Public source and risk

[Agent door](https://hunterkiller.io/for-agents), [proof](https://hunterkiller.io/proof),
[privacy](https://hunterkiller.io/legal/privacy), [risk](https://hunterkiller.io/legal/risk).
Never infer a future return or trade recommendation from this data.
The paper examples retain their costs and losing periods. Those results describe
a simulation, not live performance.
