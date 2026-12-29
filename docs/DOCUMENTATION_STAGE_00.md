# Stage 00 — Project setup and baseline audit

## What I did

I confirmed that `C:\Users\muiga\OneDrive\Documents\XAU_BTC QUANT PROJECT` is the canonical workspace. The folder was empty and did not contain a Git repository, so I initialized Git on the `main` branch and created the basic project structure.

I created the initial project charter, research index, and repository rules. I also recorded the external research folder containing the compiled Matrix Breakout and DSI10 EAs and their supporting research.

## What I did not do

I did not copy or modify the compiled EAs, research PDFs, market data, or any live-trading configuration. I did not run a backtest or claim that either strategy has an edge.

## Current baseline

- Instruments in scope: XAUUSD and BTC.
- Existing EA material: Matrix Breakout and DSI10.
- Compute boundary: heavy work goes to Google Colab.
- Documentation style: first person, with Codex assistance.
- Change control: every completed stage receives documentation and a Git commit.

## Next stage

I will inventory and reverse-engineer the available research and compiled EA material, starting with the written logic and metadata. The next pass must identify what can be tested locally and what requires a source-code or MetaTrader-based workflow.
