#!/usr/bin/env python3
"""Base AI agent that pays for live data via vAPI Call (x402, Base USDC)
and summarizes it with an LLM through the vAPI Router.

Flow:
1. Ask the Router LLM which chains to inspect.
2. Pay a vAPI Call x402 endpoint (LI.FI chains) settled in Base USDC.
3. Feed the paid result back to the Router LLM for a short summary.
"""
import json, os, subprocess, sys, urllib.request

ROUTER_URL = os.environ.get("VAPI_ROUTER_URL", "https://api.vapinetwork.ai/router/v1/chat/completions")
ROUTER_KEY = os.environ.get("VAPI_ROUTER_KEY", "")
MODEL = os.environ.get("VAPI_MODEL", "venice/llama-3.2-3b")
VAPI_CLI = os.environ.get("VAPI_CLI", "vapi")

def router_chat(prompt):
    """LLM inference through the vAPI Router via the official CLI."""
    out = subprocess.run([VAPI_CLI, "router", "chat", "--model", MODEL,
                          "--max-tokens", "200", prompt],
                         capture_output=True, text=True, timeout=180)
    if out.returncode != 0:
        print(out.stderr[-1000:], file=sys.stderr); sys.exit(1)
    try:
        data = json.loads(out.stdout)
        return data["choices"][0]["message"]["content"].strip()
    except Exception:
        return out.stdout.strip()[-1000:]

def paid_call():
    """Pay the LI.FI chains endpoint through vAPI Call x402 (Base USDC)."""
    out = subprocess.run([VAPI_CLI, "pay", "lifi", "--endpoint", "chains",
                          "--body", '{"chainTypes":["EVM"]}', "--max", "0.01", "--json"],
                         capture_output=True, text=True, timeout=180)
    print(out.stdout[-2000:])
    if out.returncode != 0:
        print(out.stderr[-1000:], file=sys.stderr); sys.exit(1)
    return out.stdout

def main():
    print("== Step 1: Router LLM plans the data fetch ==")
    print(router_chat("In one sentence: why would an agent fetch the list of EVM chains before bridging?"))
    print("\n== Step 2: Paid vAPI Call x402 (LI.FI chains, Base USDC) ==")
    result = paid_call()
    print("\n== Step 3: Router LLM summarizes the paid result ==")
    print(router_chat(f"Summarize this paid API result in two sentences:\n{result[:3000]}"))

if __name__ == "__main__":
    main()
