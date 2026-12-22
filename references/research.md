# Source checklist, product schema and calculation rules

## Source order

- BOT daily banking rates: https://www.bot.or.th/th/statistics/interest-rate.html (benchmark; rate ranges do not establish product eligibility or special promotions).
- BOT product comparison: https://app.bot.or.th/1213/MCPD/ProductApp/Deposit (discovery; bank-supplied data may lag or omit campaigns).
- DPA: https://www.dpa.or.th/Deposit-Protection-Scheme ; https://www.dpa.or.th/coverage-limit ; https://www.dpa.or.th/Protected-Financial-Products ; https://www.dpa.or.th/Protected-Financial-Institutions ; https://www.dpa.or.th/faq (verify current rules and institutions, including bank identity/brands and deposit protection exclusions).
- Revenue Department: https://www.rd.go.th/ and BOT consumer guidance https://www.bot.or.th/th/satang-story/rights-responsibility/fixed-interest.html and https://www.bot.or.th/th/satang-story/rights-responsibility/saving-interest.html . Verify current applicable Thai tax law/eligibility each run. Check withholding, filing choice and actual exempt qualification. Never presume age-related exceptions, low savings interest totals or monthly-deposit exemption without conditions.
- The official bank product page, Sales Sheet, dated deposit-rate PDF/notice, latest notices, legal terms and any campaign quota closure. Link directly. For financial strength outside insurance refer to current official regulator/financial statements and audited disclosures; do not use arbitrary scores. If web access is unavailable, explain that a current product ranking cannot be verified; offer hypothetical calculations instead.

## Product record (one row per specific product and term)

Record fields (use unknown rather than guesses):
- Bank brand, legal/licensed institution, product name, official product type, THB or other currency, channel/branch/app; bank/institution coverage status.
- Status (active per announcement, confirmed closed, quota uncertain, outdated or unavailable), effective date, end date, campaign-wide cap and source/retrieval time. Record each source URL; distinguish dates.
- Term start/end and maturity definition; opening minimum, deposit minimum per transaction or month, maximum balance, cap on promotional rate, aggregate per-person/account limits, minimum maintaining balance, cash-flow schedule, permitted top-ups and whether rate is locked per deposit.
- Rate type and full tiers (balances, dates/periods, thresholds, whether truly marginal or a rate on the entire balance), annualized gross effective average at stated amount, promotional vs standard rate; payout frequency, destination, compounding and day-count method.
- Eligibility: age, individual vs joint, nationality/residency, existing/new customer, new funds, related account requirement, required insurance/fund/fees, number of accounts, online/branch availability.
- Withdrawal before maturity: minimum holding period, partial vs full withdrawal, rate forfeiture/penalty, loss of tax privilege, notice and withdrawal limits. Maturity: renewal/standard rate, automatic transfer or action required. Charges and fees.
- Tax eligibility/status (unknown if not determined), withholding estimate, net interest/return and cash at maturity, statutory protection and projected protected/unprotected balance per licensed institution, and material liquidity/rate risks.

## Calculation safeguards

- Non-compounding simple interest for a single tranche: principal × (annual rate % / 100) × interest-bearing days / contractual year denominator. Show approximate month/12 estimates only if dates/day-count are unavailable, label them, and use the same comparison method.
- Marginal balance tiers: split balance into actual portions in each tier and sum interest; whole-balance brackets apply one eligible rate to all qualifying balance only if terms say so. Time tiers: split interest-bearing dates into periods at each rate and sum. Split both when necessary. Do not treat highest tier as the entire deposit.
- Monthly savings: build a schedule of deposit dates, amounts and applicable rates. Calculate separate actual days until payout for each installment. For fair comparison of cash-flow schedules, calculate annualized IRR (XIRR, explaining date basis and any assumptions) where possible, or compare equal cash flows and net baht instead. Do not pretend exposure-weighted simple yield equals IRR or effective compounding yield.
- Reinvested interest or variable balance: reconstruct dated cash flows, compound only if retained as interest-bearing principal under the terms; calculate next period from actual balance. Avoid double counting interest that is paid to another account. For interest paid before maturity, distinguish total cash received throughout horizon from cash paid at maturity.
- Gross sum less actual withholding and fees gives estimated net earnings. Account for required ancillary product costs if user accepts them; for lowest-risk plan exclude investments/insurance requirements by default. If applicable tax is unknown, show plausible scenarios with eligibility caveat (no universal 15% assumption). Follow bank-specific rounding, actual withholding timing and contractual denominators where verified. Report both period return and comparable annualized meaning; label simple annualization vs XIRR/effective yield.
- Protection: verify live limit from DPA, not stale memory. Conservative headroom = current protection limit minus other eligible balances at that institution and estimated peak accrued interest; account for all new deposits and any applicable adjustments in DPA rules. For an illustrative case with a THB 1m verified current limit, starting at exactly THB 1m with earned interest/same-bank savings may exceed the limit. Do not present full coverage if existing balances are unknown. Check projected peak during full horizon; note that a bank's promotional maximum is not the insurance maximum.
- Optimizing a ladder: select deposit durations that fit planned usage dates; reserve enough liquid cash, enforce all minimums/caps/eligibility, add net accruals across legal banks and keep a coverage buffer, compare allocations over same horizon. If no future interest rate is known, present no-reinvestment/explicit reinvestment scenarios. Never maximize a longer term's total nominal interest against a shorter term as if equivalent.

## Regression examples (hypothetical, not current products)

- A balance of THB 100,000 earning 3% on its first 10,000 and 0.8% on the remaining 90,000 earns THB 1,020 in one 365-day year before tax, a simple annualized 1.02%, not 3%. If 15% withholding is verified, estimated net is THB 867.
- A six-month term at 1.2% annualized on THB 100,000 with 15% withholding yields approximately THB 510 net using 6/12 years; date-based results will differ slightly. Do not compare that six-month net amount directly with 12-month earnings without aligning horizon.
- Monthly contribution THB 10,000 for 24 months is not THB 240,000 held for 24 months. Each installment earns for its remaining time and rate may vary by deposit date; model monthly dated flows.
