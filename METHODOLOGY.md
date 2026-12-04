# Methodology

How every figure in `data/services.csv` is produced, checked, and corrected. If a figure cannot be produced by the rules below, it is left blank and marked source required. We do not invent fees, times, or rates for any service.

## 1. Principles

1. Source before figure. Every non-blank fee, time basis, route, custody, and verification claim needs a source we opened, and a date we opened it.
2. Dated, not timeless. A figure is a claim about a date, not a permanent fact. The checked date travels with the figure everywhere it is shown.
3. Blank is honest. Blank means we have not sourced it yet. It never means zero fee, instant time, or safe custody.
4. Terms over marketing. Where a homepage and the terms disagree, the terms win, and the gap is noted.
5. Direction is separate. BTC to XMR and XMR to BTC are checked and recorded as two fields. Support for XMR in general proves neither direction on its own.

## 2. Fees

### Fields

- `fee_published` - the fee exactly as the service publishes it, in its own units, for example a percent of the swap amount, a flat amount, or a statement that the fee is inside the quoted rate.
- `fee_source` - a link or document reference to where that fee is published: fee page, terms, pricing section, or a dated quote test recorded by us.
- `fee_checked_date` - the ISO date (YYYY-MM-DD) we opened that source.

### Rules

- All three fields must be filled before the generator shows a fee. If any one is missing, the table shows: Source required.
- We do not convert a fee hidden inside a quoted rate into a percent unless we have a dated quote test and a reference price from the same time, and then both inputs and the arithmetic are recorded in `notes`.
- Network fees (miner fees, bridge fees, withdrawal fees) are not merged into the service fee. If a source separates them, the note says so. If a source does not separate them, the note says that too.
- Refund terms, hold costs, and penalties are not fees. They belong in `notes`. Example from the seed index: a refusal cost reported for one service is a note about that service, not its swap fee.
- Test amount basis for any quote test we run ourselves: a single stated amount per direction, recorded in the note with the date, time, pair, and amount, so a reader can repeat the test. Until a quote test is recorded, no test-derived figure is published. The planned standard test amounts, to be confirmed at first live check, are 0.01 BTC for BTC to XMR and 1 XMR for XMR to BTC. These are test sizes only, not rates, limits, or recommendations.

## 3. Estimated time

### Definition

Estimated time has two parts, always recorded and shown separately in `est_time_basis`:

1. Network time: the time for the deposit chain to reach the number of confirmations the service requires, plus the payout chain confirmation the user waits for. This is estimated from the required confirmation count stated by the service, not from a promise on a homepage.
2. Provider processing time: the time the service says it takes to execute and pay out after the deposit is confirmed, taken from its own published text or a dated test.

### Rules

- We never add the two parts into a single headline number unless both parts are sourced, and even then both parts stay visible next to the total.
- If the confirmation requirement is not published, network time is left blank.
- If processing time is not published or tested, provider time is left blank.
- Block times vary. Network time is an estimate based on confirmation count, not a guarantee, and the wording in every output says estimated.
- P2P and atomic routes have no provider processing step in the same sense. For those rows, `est_time_basis` describes the trade or protocol step instead, for example counterparty response or atomic swap lock and redeem steps, only where sourced.

## 4. Route details

The `route` field uses this fixed vocabulary:

- `deposit_address` - the user sends coins to an address the service controls, the service executes, then pays out.
- `dex_bridge_routed_sign_from_wallet` - the swap is routed through DEX or bridge liquidity and the user signs from their own wallet, with no deposit taken into service custody.
- `aggregator_via_partner` - an aggregator or directory routes the swap to an executing partner. The partner's custody and verification rules apply, so the partner must be named in `notes` where known.
- `atomic_swap` - a protocol-level exchange using adaptor signatures, hash locks, or an equivalent trustless mechanism.
- `p2p_escrow_or_reputation` - a peer-to-peer trade using escrow, multisig, or a reputation model, with a human counterparty.
- `cex_account` - a centralised exchange account trade. Custodial account, identity required up front unless a sourced note says otherwise.
- `wallet_provider` - a swap inside a wallet app, executed by a named provider. The provider's properties apply, not the wallet's.
- `not_applicable_xmr_not_supported` - used for contrast rows where no native XMR route exists.

If a route does not fit the vocabulary, we add a term here first, with a definition, before using it in data.

## 5. Custody model

The `custody` field uses this fixed vocabulary:

- `non_custodial_sign_from_wallet` - the service never takes possession of the deposit. It cannot freeze what it never holds.
- `custodial_deposit_address` - the service holds the deposit in flight and can hold, delay, or return it under its terms.
- `passthrough_partner_custody` - an aggregator holds nothing itself, but the executing partner does.
- `on_chain_or_atomic` - settlement is on-chain or atomic, controlled by protocol rules rather than a service balance.
- `escrow_or_multisig` - funds sit in escrow or a multisig arrangement during a P2P trade.
- `custodial_account` - funds sit in an account the service controls.

Custody is judged from the flow and the terms, not from a frictionless or privacy claim on a homepage.

## 6. Verification behaviour

The `verification_behaviour` field records behaviour in practice, using this scale from the broad index:

- `none_found` - no identity checks found in terms or reports at the checked date.
- `soft` - checks only above stated limits, or when a transaction is flagged.
- `shotgun` - the deposit can be held after it lands until identity documents are provided.
- `full` - identity is required up front, before trading.
- `via_partner` - for aggregators, the executing partner's behaviour applies.
- `unverified` - we could not confirm the behaviour from an opened source.

This field describes what can happen to a deposit. It is not a recommendation to evade any service's lawful checks, and it is not legal advice.

## 7. Unverified marking

- Any field we could not confirm from an opened source is set to `unverified` where the schema has a value, or left blank where the schema expects a sourced figure (fees and time basis).
- Unverified rows stay in the dataset, clearly marked, because a marked gap is more useful than a silent omission or a guessed value.
- The generator prints unverified direction support as: Unverified, not as yes.

## 8. Sources for the seed data

Seed rows come only from the broad Crypto Swap Index, last full check 17 November 2026, compiled from service directories that grade this market (including Monerica, OrangeFren, Swapzone, Trocador partner references, BestChange, Cryptwerk, and Swappas), plus the services' own terms as summarised there. No fee or time figure appears in that index, so no fee or time figure appears in the seed data. First live fee and time checks are a separate, dated pass.

## 9. Recheck cadence

- Full recheck: every 4 weeks, all rows. Liveness, XMR support, custody, route, and verification behaviour.
- Fee and time spot check: every 2 weeks for rows in the generated top comparison tables, sooner if a service announces a change.
- Event-driven recheck: within 7 days of a credible report of closure, seizure, delisting, hack, or terms change for a listed service.
- Every recheck updates the relevant checked date. A row not rechecked on schedule keeps its old date, so staleness is visible rather than hidden.

## 10. Corrections process

1. A correction arrives as an issue or pull request with a source link: current terms, a fee page, or a dated quote test.
2. We open the source, check it against the current row, and note any marketing and terms gap.
3. If the correction holds, we update the row, set the checked date to the recheck date, and describe the change in the commit message.
4. If it does not hold, we reply on the issue with what we found and leave the row unchanged.
5. Disagreements about ranking are not corrections to data. The dataset is shared, the sorting is the reader's choice.

## 11. Disclosure

We are CryptoSwap, a frictionless, non-custodial swap service, and CryptoSwap is a row in this dataset. We apply the same source, date, and blank-field rules to our own row as to every other row, and our fee and time fields stay blank until a dated published source is recorded in the same way. We are not an official Monero or Bitcoin exchange and we are not affiliated with any listed service, the Monero Project, or Bitcoin Core.
