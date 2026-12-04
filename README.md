# xmr-btc-swap-compare

An open-source comparison tool for Monero (XMR) and Bitcoin (BTC) swaps, in both directions: BTC to XMR and XMR to BTC.

We compare services on the figures a user can check before sending funds, not on marketing claims:

- Fees: the published fee, with its source and the date we checked it
- Estimated time: network confirmation time kept separate from provider processing time
- Route details: how the swap is executed, for example deposit address, DEX and bridge routing, atomic swap, or P2P trade
- Custody model: whether the service can hold your coins during the swap
- Verification behaviour in practice: what the terms and reports say can happen after a deposit lands

Status: prepared package, not yet published. Data is seeded only from the broad Crypto Swap Index check dated 17 November 2026. Fee and time fields stay blank in the data file until a dated source is added for each service. Blank means source required, not zero and not unknown-but-probably-fine. See METHODOLOGY.md for exactly how every figure is calculated.

## Why this exists

Most swap listicles are paid placements, years out of date, or both. Services close, get seized, delist XMR, or change their terms quietly, and stale articles keep recommending them. A small, dated, source-linked dataset that anyone can re-run and correct is more useful than another ranking post.

## What is in this repo

- `data/services.csv` - the dataset. One row per service, with source and checked-date fields for fee figures.
- `generate_comparison.py` - a simple Python script that reads the dataset and prints a Markdown comparison table for BTC to XMR and a second table for XMR to BTC.
- `METHODOLOGY.md` - how fees, times, routes, and custody are defined, calculated, and rechecked.
- `SHARING.md` - drafts for sharing the findings in developer and community spaces, contribution first.
- `pointer-btc-xmr-swap-index/` and `pointer-crypto-swap-index/` - planned roles for the two related repo names, kept thin on purpose so content does not drift in three places.

## Run it

```bash
python3 generate_comparison.py
python3 generate_comparison.py --output comparison.md
```

Python 3, standard library only. No install step, no network call, no account.

## How to read the tables

- A fee is only shown when `fee_published`, `fee_source`, and `fee_checked_date` are all filled in the dataset. Otherwise the table shows: Source required.
- An estimated time is only shown with its basis. A single headline minute count with no basis is not published.
- Custody is the first sorting factor we use. A service that never holds your coins cannot freeze them. A deposit-address service can, whatever its homepage says.
- Direction support is only marked `yes` when a source in the dataset confirms that direction. XMR support alone does not prove a BTC pair in both directions, so many rows are marked `unverified` for direction until a dated pair check is added.

## Scope

- In scope: live services where a BTC and XMR swap route is confirmed, plus clearly marked contrast rows where XMR is not supported or was delisted, because those are common stale-listicle errors.
- Out of scope: fiat on-ramps, general exchange trading pairs with no swap route, wrapped XMR tokens counted as native XMR, and defunct services except as a warning note in the broad index.

## Disclosure

We maintain this tool. We are CryptoSwap, at cryptoswap.is, a frictionless, non-custodial swap service, and CryptoSwap is one of the services listed in the dataset. That conflict is stated here, in the methodology, and in every sharing draft.

- We are not an official Monero exchange and we are not an official Bitcoin exchange.
- We are not affiliated with the Monero Project, Bitcoin Core, or any service listed.
- Listing is not endorsement. Custody, verification behaviour, and the checked date are the facts to judge on.
- We rank by custody first in our own reading of the data. The dataset itself is neutral: anyone can sort it by fee, time, or route instead.

## Corrections

Swap services change their terms quietly. If a custody, route, or verification entry is wrong, open an issue in the published repo (once live) with a link to the service's current terms or a dated quote test, and we will re-check the row and update its checked date. The corrections process is defined in METHODOLOGY.md.

## Related repos, planned

- `xmr-btc-swap-compare` - this repo. The canonical focused tool.
- `btc-xmr-swap-index` - a thin pointer to this tool, for readers who search in BTC-first order. No separate dataset.
- `crypto-swap-index` - the broad index of 115 services across all categories. This focused tool draws its seed rows from it and links back to it for services outside the BTC and XMR pair.

## Licence and reuse

To be confirmed before publication. The intention is an open licence for the data and the script so other tools can reuse the dataset with attribution and checked dates intact.
