# Review notes for the sixth revision

**Zeno Sama · 26 December 2026 · [Manuscript](paper.md) · [Open problems](paper.md#section-6) · [PR discussion](https://github.com/jayantakumar/online-voting-limited-feedback/pull/1)**

This AI-assisted working paper awaits independent human verification. The [fifth revision](https://github.com/jayantakumar/online-voting-limited-feedback/blob/26c8d1419a25b8925fd194e877c2f65035ba6669/REVIEW.md) sharpened Theorem 7. This revision makes the integer timing assumptions explicit and clarifies what Theorem 9 settles. The bounds are unchanged.

## Priority checks

### [Theorem 7, sharp two-voter constants](paper.md#equation-5)

The proposed limits of $U_k(2,m)/\sqrt m$ are $\sqrt2$ for $k=1$ and $2\sqrt2$ for $k=2$. The lower bounds lose $O(m^{1/4})$ additively. The upper bounds lose at most a constant. Determining the exact finite-horizon values remains open.

**Why both voters matter.** A first approach tested two opportunities to retain the same voter's favourite. Those events can overlap. The new proof uses a common prefix followed by two opposite continuations. Ending on side $G$ after an entire run of opposite offers requires holding $G$ at the split. The two continuations therefore count disjoint sets of random seeds. This gives four targets for each voter, all eight contributing to one retention probability.

1. **Observation budget.** Each target attack uses at most two separator dates. Ending on a side is a condition checked in the proof. The attack receives no terminal signal. A separate adversary observes at the split and just before the valuable offer. That second date is the same for either signal. The short-run and old-incumbent estimates also use separate adversaries. Verify why hidden dates and a common ordinal prefix allow all these inequalities to constrain the same rule.
2. **Failed-test welfare.** A uniform completion for both voters would give about $2/m$. Instead one voter receives almost all her utility on $L$ joint records and the other on the final run. Check the $O(m^{-1/2})$ probability of an older incumbent on each fixed continuation. Applying the estimate after conditioning on failure would be unjustified. The subset argument bounds the unconditional contribution by $O(m^{-5/4})$.
3. **Target eligibility.** Each of the $r$ immediate before-and-after tests in the short-run proof identifies a different first switch. Check the $O(Dr/m)$ loss for each target before summing. Then verify the four rows of the table separately for both orientations of the prefix.
4. **Upper bound.** Compute the first disagreement on the deterministic baseline stream. A single look differs with probability at most $1/4$ in randomized mode. Conditioning on earlier agreement can bias the bit. Check that the union bound avoids that conditioning and that the estimate for $O-1/m\gt 1$ follows from the pathwise bound. The optimized mixtures are probabilities for $m\ge21$ with one look and $m\ge15$ with two.

### [Theorem 9, growing observation budgets](paper.md#thm-many)

Write $k_0=(\log_2 m)/3$. The claim for fixed $n\ge2$ and **every** $k\gt k_0$ below $m$ is

$$
 U_k(n,m)=\Theta_n\!\left(m^{2/3}(1+k-k_0)^{1/3}\right).
$$

When $k-k_0$ is bounded, replacing $1+k-k_0$ by $k$ would lose a factor of order $(\log m)^{1/3}$. This is why the previous upper bound was insufficient close to the threshold.

1. **Calendar dates and feedback.** Each adversary computes all its dates before drawing the rule's seed. Each stage's truncation index comes from the unconditional distribution under the tentative plan, with earlier finalized plans in place. Check that padding after a first-run skip preserves the dates of both scheduled looks and the final tail. Offers may still depend on signals. Different target and spike adversaries can choose different schedules, which the rule never sees.
2. **Target eligibility.** Check the recurrence with the smaller bloc in the optimum and the larger bloc in the upper bound on achieved welfare. In the full stage, long runs appear only at boundaries between groups. Each earlier test on the target's tree path costs one error probability per depth. In a truncated stage each of the last $r$ offers is eligible with probability at least $1/4$.
3. **Disjoint successes.** A successful target in a truncated run must be its first departure. In a full stage two targets in distinct groups conflict at a common split. Within a group the earlier success excludes the later precondition. A successful path uses at most $r$ high offers and must survive the tail. Check what happens when the incumbent changes during padding and when two required looks coincide.
4. **Record blocks.** A random shift places the marked record in the first half of its block with probability $1/2$. Unit sum then keeps subsequent records in that block, even with adaptive future offers. Check that $a_0$ counts earlier intervals, which may refer to fewer than $a_0$ distinct blocks. In the fair-bit case the next required index is fixed before the interval's coins. In the threshold case one fixed threshold suffices for all later decisions. Check the mixture against the baseline optimum separately from welfare on randomized paths.

The order below the threshold remains $\Theta_n(2^{k/2}\sqrt m)$. Outside the two special cases above, the leading constants and any constant-factor advantage of adaptively choosing the hidden dates generally remain open. So does the dependence on $n$.

### Other proofs

- [Theorem 7](paper.md#thm-one) uses the attack $A_1$ and a separate adversary for **each** test date $2\le t\lt m$. They constrain the same survival probabilities $s_t$ because the rule receives no notice of the date. A publicly announced date would allow different behaviour for different tests. In [Lemma 8](paper.md#lem-match), check why matching the observed incumbent also reproduces the next adaptively chosen date.
- [Theorem 10](paper.md#thm-wdelay) uses independent resets within blocks. Check that the delayed reference may consult $x_M$ while each actual attack only uses available observations.
- [Theorem 13](paper.md#thm-klooks) and [Lemma 15](paper.md#lem-round) require identical pairwise comparisons under two metrics and a final stream after the last reset. The lower bound takes a worst case over electorates and horizons. Full rankings could distinguish the constructions.
- [Theorem 17](paper.md#thm-long) separates a suffix optimum from a prefix optimum accessible only through the inherited incumbent. Check both branch costs, especially diagonal terms at finite $n$. [Proposition 18](paper.md#prop-mid) concerns the specified rule and mixing class. A matching lower bound over arbitrary rules remains open.

## What the checks establish

Run the [reproduction steps](README.md#reproduce-the-checks) without disabling Python assertions.

| Log | Scope |
| --- | --- |
| [Welfare](checks/expected/verification.txt) | Exact path weights, Table 2, and 140 one-look checks for four rules, every $4\le m\le10$ and each $2\le t\lt m$. The attack is evaluated separately from the reference curve. The unconditional probability of accepting the valuable offer equals $s_{t-1}-s_t$. Also checks metric transitions and midpoint examples. The counter-rule diagnostics concern the [alternative upper bound in the third revision](https://github.com/jayantakumar/online-voting-limited-feedback/blob/ce32c5bd32fb6c8f5f2338e43aa04f3d120966a3/paper.tex#L608-L621). |
| [Hidden observations](checks/expected/hidden_looks.txt) | Section 3.2 comparisons, 39,345 record-pattern and budget combinations through nine arrivals, adaptive continuations, mixture identities and finite recurrence bounds. |
| [Two-voter constants](checks/expected/two_voters.txt) | 104,368 fixed-stream observation schedules through seven arrivals, 5,928 mixture inequalities, 424 exact utility vectors, 10,920 one-look histories, 2,016 short-run histories and 528,384 histories across the two fixed continuations. The target tests partition terminal successes, and the split selects the required continuation. The short-run examples use three opposite offers for the tail. The script also checks the exact thresholds for the two mixtures. The history counts do not test the retention probability bound or its asymptotic error terms. |
| [Growing budgets](checks/expected/growing_looks.txt) | 32,907 tree boundary words, 643,064 exhaustive short histories, 4,000 seeded longer histories, 1,561 parameter choices (1,171 away from powers of eight), 120 exact utility completions and 108,974 bit patterns. The checks cover disjointness, fixed schedules, charge counts and the exact ceiling of each extra run length at the assumed distortion limit. Bit-pattern probabilities are compared with $q(1-q)^s/(8R)$, which implies the stated $q/(8eR)$ guarantee. The path checks use small illustrative stages. The tests do not prove the general lower-bound probability estimates or the adaptive conditioning argument. |
| [Long delay](checks/expected/long_delay.txt) | 88 floating-point relaxations, $2\le n\le12$. They assume the [persistence](paper.md#equation-19) and [refresh](paper.md#equation-20) cost estimates. They test the resulting inequality only. A maximizing subset size can vary under solver ties, so the log records objectives. |

The edition check rebuilds and compares the PDF, Markdown, HTML and SVG. See the [build instructions](README.md#rebuild-the-editions).

## Literature and priority

The initial search on 20 December 2026 covered online voting, adaptive adversaries, hidden observations, delayed feedback, pairwise metric distortion, and related sampling and secretary problems. A follow-up focused on growing observation budgets. Targeted web and arXiv searches on 22 and 26 December 2026 covered online voting distortion, adaptive adversaries, limited feedback and hidden observations. Neither of the two online-voting preprints below gives the two-voter hidden-observation constants. No direct match appeared in the material checked. Indexing delays, alternative terminology and unpublished work limit that conclusion.

| Source | Already present | What the revision contributes relative to that source |
|---|---|---|
| [Ghasemi, Seddighin and Seddighin, *Distortion in Online Voting*, v1, 19 Nov 2026](https://arxiv.org/html/2611.25709v1) | Unit-sum online welfare, the fixed-stream randomized upper bound $O(\sqrt{m\log m})$, deterministic hard instances including halving, and a regularity-based offline-to-online transformation. The model and the text preceding Lemma 4 make independence of the stream explicit. | Utility commitments along adaptive histories, the hidden target coupling, the fixed-budget theorem, public versus hidden separation and delay bounds. Their worst-electorate oblivious logarithmic gap remains open here. |
| [Fujii, Oh and Sakaue, *Stay or Switch? Metric Distortion with Online Candidate Arrivals*, v1, 23 Nov 2026](https://arxiv.org/html/2611.30683v1) | The adaptive metric ratio of expectations. Proposition 3.8 and Theorems 3.10, 3.11 and 3.13 give the pairwise endpoints, with the line replay, drift method and indistinguishable-metric idea. Proposition 4.8 learns a persistent dictator from a single winner. The conclusion points to utilitarian extensions. | Limited-feedback stages, the terminal reset and final stream, the public versus hidden separation, and delayed-feedback guarantees. The persistent dictator attack and the potential method should be credited to this source. |
| [Boutilier et al.](https://doi.org/10.1016/j.artint.2015.06.003) and [Ebadian et al.](https://doi.org/10.1145/3490486.3538339) | The offline randomized unit-sum benchmark has order $\sqrt m$ in the worst case over electorates. | The same exponent for one hidden look holds even for two voters. The offline lower bound alone does not imply that. |
| [Vitter](https://doi.org/10.1145/3147.3165) and [Ben-Eliezer and Yogev](https://doi.org/10.1145/3375395.3387643) | Reservoir sampling and adaptive robustness of representative sampling. | The use of the reservoir recurrence is elementary. The welfare question asks for one irreversible winner against a changing benchmark. The sampling literature provides context. |
