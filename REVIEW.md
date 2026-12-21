# Review notes for the third revision

**21 December 2026 · [Manuscript](paper.md) · [Open problems](paper.md#section-6) · [PR discussion](https://github.com/jayantakumar/online-voting-limited-feedback/pull/1)**

This is an AI-assisted working draft. Independent human verification, author approval and an updated literature search remain pending. The [previous report](https://github.com/jayantakumar/online-voting-limited-feedback/blob/1f8595477a214d2c682d2f247c2889598b4799e7/REVIEW.md) records the earlier revisions. The review comments on that commit predate the new lower bounds in Section 4.2.

## Priority checks

### [Theorem 9, growing observation budgets](paper.md#thm-many)

For fixed $n\ge2$, arbitrarily slow divergence of $k$ forces distortion divided by $\sqrt m$ to diverge. A fixed polynomial increase in $m$ requires $k=\Omega(\log m)$ and that condition suffices. Please check the following steps independently.

1. **Binary tree.** On a common ordinal stream, survival on side $A$ after a long run of $B$ offers is rare. Each target leaf tests a different subset of stage endpoints. The dates can be sorted in advance. Two leaves disagree at the first split that separates them. Thus all the successful tests share one small probability budget. Check the run lengths at each depth, the union bound before the target, and the completion of utilities after the first failure.
2. **Adaptive stages.** The reference process chooses its phases using earlier observations. A list of candidate targets is selected from the unconditional distribution before the seed is drawn. Check that the unconditional eligibility bound holds for each retained target and that no path can succeed twice. In particular, success in one stage forces later stages to skip phase II. At most $2r$ high offers can be made before stopping. Verify that all looks, including the tail check, fit the budget.
3. **Upper bounds.** Lemma 8 loses at most one fair coin per interval. For the counter rule, a look can select histories on which a designation is active. The proof charges the entire probability of the first such look. The interval estimate applies only after conditioning on a clean entry history with fresh future coins.

The ratio is bounded for $k=O(1)$. An unbounded sequence with a bounded subsequence can have an unbounded ratio without a limit of infinity. The exact order across $(\log_2 m)/3<k<m^{1/4}$ remains open. So do the leading constant for two voters and two looks and the optimal dependence on $n$.

### Other proofs

- [Theorem 7](paper.md#thm-one) uses the attack $A_1$ and a separate adversary for **each** test date $2\le t<m$. They constrain the same survival probabilities $s_t$ because the rule receives no notice of the date. A publicly announced date would allow different behaviour for different tests. In [Lemma 8](paper.md#lem-match), check why matching the observed incumbent also reproduces the next adaptively chosen date.
- [Theorem 10](paper.md#thm-wdelay) uses independent resets within blocks. Check that the delayed reference may consult $x_M$ while each actual attack only uses available observations.
- [Theorem 13](paper.md#thm-klooks) and [Lemma 15](paper.md#lem-round) require identical pairwise comparisons under two metrics and a final stream after the last reset. The lower bound takes a worst case over electorates and horizons. Full rankings could distinguish the constructions.
- [Theorem 17](paper.md#thm-long) separates a suffix optimum from a prefix optimum accessible only through the inherited incumbent. Check both branch costs, especially diagonal terms at finite $n$. [Proposition 18](paper.md#prop-mid) concerns the specified rule and mixing class. A matching lower bound over arbitrary rules remains open.

## What the checks establish

Run the [reproduction steps](README.md#reproduce-the-checks) without disabling Python assertions.

| Log | Scope |
| --- | --- |
| [Welfare](verification.txt) | Exact path weights, Table 2, and 140 one-look checks for four rules, every $4\le m\le10$ and each $2\le t<m$. The attack is evaluated separately from the reference curve. The unconditional probability of accepting the valuable offer equals $s_{t-1}-s_t$. Also checks short counter-rule prefixes, parameter inequalities, metric transitions and midpoint examples. |
| [Hidden observations](hidden_looks.txt) | Section 3.2 comparisons, 39,345 record-pattern and budget combinations through nine arrivals, adaptive continuations, mixture identities and finite recurrence bounds. |
| [Growing budgets](growing_looks.txt) | All 65,814 endpoint words through depth four, 12,400 short adaptive paths, 234,388 target tests and 48 rational utility completions. The enumeration checks pathwise disjointness for the tested sizes. It cannot establish probability bounds for arbitrary randomized rules or asymptotic constants. |
| [Long delay](long_delay.txt) | 88 floating-point relaxations, $2\le n\le12$. They assume the [persistence](paper.md#equation-19) and [refresh](paper.md#equation-20) cost estimates. They test the resulting inequality only. A maximizing subset size can vary under solver ties, so the log records objectives. |

## Literature and priority

The initial search on 20 December 2026 covered online voting, adaptive adversaries, hidden observations, delayed feedback, pairwise metric distortion, and related sampling and secretary problems. A follow-up focused on growing observation budgets. No direct match for these thresholds was identified in the material checked. Indexing delays, alternative terminology and unpublished work limit that conclusion.

| Source | Already present | What the revision contributes relative to that source |
|---|---|---|
| [Ghasemi, Seddighin and Seddighin, *Distortion in Online Voting*, v1, 19 Nov 2026](https://arxiv.org/html/2611.25709v1) | Unit-sum online welfare, the fixed-stream randomized upper bound $O(\sqrt{m\log m})$, deterministic hard instances including halving, and a regularity-based offline-to-online transformation. The model and the text preceding Lemma 4 make independence of the stream explicit. | Utility commitments along adaptive histories, the hidden target coupling, the fixed-budget theorem, public versus hidden separation and delay bounds. Their worst-electorate oblivious logarithmic gap remains open here. |
| [Fujii, Oh and Sakaue, *Stay or Switch? Metric Distortion with Online Candidate Arrivals*, v1, 23 Nov 2026](https://arxiv.org/html/2611.30683v1) | The adaptive metric ratio of expectations. Proposition 3.8 and Theorems 3.10, 3.11 and 3.13 give the pairwise endpoints, with the line replay, drift method and indistinguishable-metric idea. Proposition 4.8 learns a persistent dictator from a single winner. The conclusion points to utilitarian extensions. | Limited-feedback stages, the terminal reset and final stream, the public versus hidden separation, and delayed-feedback guarantees. The persistent dictator attack and the potential method should be credited to this source. |
| [Boutilier et al.](https://doi.org/10.1016/j.artint.2015.06.003) and [Ebadian et al.](https://doi.org/10.1145/3490486.3538339) | The offline randomized unit-sum benchmark has order $\sqrt m$ in the worst case over electorates. | The same exponent for one hidden look holds even for two voters. The offline lower bound alone does not imply that. |
| [Vitter](https://doi.org/10.1145/3147.3165) and [Ben-Eliezer and Yogev](https://doi.org/10.1145/3375395.3387643) | Reservoir sampling and adaptive robustness of representative sampling. | The use of the reservoir recurrence is elementary. The welfare question asks for one irreversible winner against a changing benchmark. The sampling literature provides context. |
