# vAPI Base Agent

A standalone Python AI agent that uses [vAPI Network](https://vapinetwork.ai) for real:
it plans with an LLM through the vAPI Router, pays a live **vAPI Call x402 endpoint**
(LI.FI `chains`) settled in **Base USDC**, then summarizes the paid result with the Router LLM.

## Reproduce in under 10 minutes

Requirements: Python 3.10+, Node 18+, a vAPI account with a linked agent wallet
funded with a little Base USDC, and a vAPI Router key.

```bash
npm install -g vapi-network   # provides the `vapi` CLI used for x402 payment
cp .env.example .env          # fill in VAPI_ROUTER_KEY
export $(cat .env | xargs)
python3 agent.py
```

The run prints the Router plan, the paid Call receipt (including the Base
transaction), and the LLM summary of the paid data. Each run costs about
$0.001 USDC for the Call plus a fraction of a cent of Router usage.

## How it works

1. `router_chat()` sends chat completions to the vAPI Router (OpenAI-compatible).
2. `paid_call()` invokes `vapi pay lifi --endpoint chains`, which settles the
   x402 payment on Base mainnet from the linked agent wallet.
3. The paid response is fed back to the Router LLM for summarization.

## License

MIT
