# Hunter Killer agent tools

Liquidation walls for Node programs and agents. Docs: https://hunterkiller.io/for-agents

The package is not on npm. In your project, install it from a clone of this repository:

```sh
npm pack /path/to/hunterkiller-examples/packages/npm
npm install ./hunterkiller-agent-tools-0.1.0.tgz
```

`npm pack` writes the package as one file into your project. Keep that file: your
`package.json` names it. Do not install the folder itself: npm only links a folder, and
the LangChain step below then cannot find `@langchain/core`.

```js
import {getLevels} from 'hunterkiller-agent-tools';
console.log(await getLevels('BTCUSDT'));
```

With LangChain, also install `@langchain/core` and `zod`, then
`const tool = await createLangChainTool(); await tool.invoke({symbol: 'BTCUSDT'})`.
The package exports `openAIFunction` for Responses function calling and
`composioToolDefinition` for custom application bindings. CrewAI is a Python
framework; use the separate `hunterkiller-crewai` package in `packages/crewai`.

Free data is 2 hours behind on six coins. Source JSON, evidence labels, snapshot
age and record links stay intact. For live data, pass `getLevels(symbol, {key})` a
Bot API key, or a free key with prepaid credits
([prices and terms](../../README.md#live-data-and-what-it-costs)). No environment
credentials are read automatically.
Calls have a 15 second timeout, no automatic retry and no payment behavior.
An HTTP failure rejects the promise. No fabricated ladder replaces a failure.
