# Referee report and novelty assessment

**Online Voting with Limited Adversarial Feedback**

20 December 2026 · Second revision · 20-page working paper

## Recommendation

**Develop this for submission after independent mathematical review.** The original has a sound central welfare argument. Its metric proof leaves a cost unaccounted for after a reset, and its reproducibility claim referred to a missing program. I would have requested major revisions. The revised paper contains a new argument for the affected claim and a new verification package. I found no unresolved mathematical contradiction in the revised proofs. This is an AI-assisted assessment, with no independent human referee or formal proof certificate.

The principal contribution is the effect of **knowing when the decision is observed**. With two voters, one announced disclosure permits distortion at most four for every horizon. One hidden observation raises the order to $\sqrt m$. The new result shows that a second hidden observation, even at an adaptively chosen time, leaves this exponent unchanged. The conclusion extends to every fixed electorate and fixed positive budget. For pairwise metric voting the public-time guarantee is at most four uniformly, while the hidden-time lower bound is $13/3$ over all electorates and horizons.

The most promising lead for a shorter submission is the welfare separation in Theorem 7, supported by Theorems 2 and 10. In a longer version, retain the metric separation and move the sampling calculations, dictatorship example and numerical diagnostics to an appendix if needed. I would not lead with a claim that this paper solves adaptive metric voting with full rankings.

## Second revision — the two-observation problem

**Conclusion.** The former gap between $m^{1/2}$ and $m^{2/3}$ closes at the lower exponent. Section 4.1, Theorem 7 and Lemma 8 give the proof on pages 8–11. With two voters and two looks, the current guarantees are

$$
  \sqrt{m/2}-O(\log m)\ \le U_2(2,m)\le
  \frac{\sqrt{225+64m}-13}{2}.
$$

**Independent approaches.** One agent investigated how a randomized rule could stay with a voter's latest record through long runs of proposals. The other tried to strengthen the lower bound by making the second observation catch players who had accepted a medium-value candidate. The lower-bound strategy had to account for two problems. Discarding a marked candidate does not prevent the rule from collecting a later improvement, and inactive branches still contribute to expected welfare. The alternative upper-bound arguments converged on a strategy that only needs to match observable decisions. Both agents rechecked the simplified proof and the two-voter constants.

**Why the upper bound survives adaptive dates.** In the usual mode the rule takes every record. In the other mode it singles out one voter, takes all of that voter's records and flips a fresh bit at each of them. A one means keep the voter's favourite until the next such record. A zero means follow all arrivals that are records for someone. Fix one adversary seed and one chosen voter. Before the interval of that voter's best baseline candidate, a zero on the last voter record in each interval preserves the observed baseline history. In the target and later intervals, a one on the last such record preserves at least the committed target value. When no new record occurs the required state simply continues. Each relevant coin is at a date fixed conditional on the history at interval entry. The next date can change after an observation. Conditioning on the eventual list of dates would generally be invalid.

**Why a factor of eight suffices with two looks.** There are at most three uninterrupted intervals. The patterns 111, 011 or 001 suffice depending on which interval contains the target. The probability for a given voter is at least $1/8$, even with arbitrarily many candidates per interval. Section 4.1 gives a legal example attaining exactly this probability for the specified rule. It does not prove that every rule must lose this factor.

**Averaging objection.** A guarantee against the best candidate on the baseline branch alone is insufficient. Every branch of both modes ends with some voter's favourite, so achieved welfare is at least $1/m$, and on the same branch the optimum exceeds it by at most $n-1$. Bounding this excess on the randomized paths and choosing the mixture to cancel the baseline benchmark gives the quadratic in equation (4). With $n=k=2$ this reduces to $x^2+15x=16m$ and the ratio is bounded by $1+x$.

**Sharper lower bound.** The original single-look attack picked one unlikely departure date. The revised analysis tests every possible date with a separate adversary. Each constrains the same survival curve $s_t$, because the rule never learns the date. Iterating the resulting recurrence proves the lower coefficient $1/\sqrt2$ when $n=2$. It does not require a second look.

## Response to the seven review points

| Point | Change in this version |
|---|---|
| 1. Section 3.2 | Used $\gamma=0.6915$, $r=0.8085$, and thresholds 0.383 and 0.617. The leading coefficient is about 0.83628784. The logarithmic comparison is close to equality, so the proof uses two rational inequalities and a sixth-order exponential partial sum. No optimality claim is made. |
| 2. No-feedback lower bound | Table 1 and Remark 1 give $\Omega(\min\{n,\sqrt m\})$, including the worst-electorate lower bound. This adapts the group construction of [Boutilier et al., Theorem 3.2](https://www.cs.toronto.edu/~cebly/Papers/Boutilier_etAl_CHLPS.pdf#page=5). |
| 3. Upper bound cap | Table 1 caps the one-look, multiple-look and public-schedule upper bounds by $m$. |
| 4. Information | Section 2 states which parameters are public and distinguishes knowledge of the budget from knowledge of the dates. |
| 5. Abstract | The upper bound shows the dependence on both $n$ and $k$. It gives $O(n\sqrt m)$ for one look. |
| 6. Theorem 17 | Added an explanation before the proof of what the redraw protects and which candidates the new dictator can still access in the two cases. |
| 7. Theorem 10 | Split the block upper bound and the delayed attack into separately labelled proofs. |

## What was checked and changed

Numbers in the first column refer to the revision. I preserved the originals and gave the revised manuscript a title reflecting its focus. The draft supplied no usable author identity, so the revision remains anonymous and records both stages of AI assistance.

| Revised location | Assessment of the input and change |
|---|---|
| Model and Theorem 2 | The adaptive welfare order $\Theta(m)$ is supported. The input also described a linear *factor* over oblivious voting. That comparison follows for fixed $n$ using the $n$ benchmark. It does not follow for arbitrary joint growth of $m,n$. The revision distinguishes magnitude and separation. |
| Lemma 3 | The reservoir and Pareto-reservoir arguments are valid. The expectation recurrence needs utilities fixed before the current coin. It would be unsafe to condition on the completed stream. |
| Lemmas 4–5 | The high-value construction works. I specified a side for the first candidate to remove the ambiguity that a singleton is both first and last. The reference process needs only rankings. Once the target is lost it can never be recovered, so histories only need to agree until that loss. |
| Proposition 6 | The family constant is correct. I replaced the heuristic integral step with convergence at each fixed test value and a monotone root squeeze. The proof now derives a finite lower bound $(a/b)/L_m$ and identifies exactly what is tight. A better constant for the whole game is still possible. |
| Theorems 7, 9, 10 | Theorem 7 settles the order for every fixed positive look budget and fixed electorate. Theorem 9 keeps the separate polynomial upper bound for growing budgets. Theorem 10 uses blocks for the upper bound. Its lower bound may consult $x_M$ in the auxiliary reference only. The actual adversary respects the delay. |
| Theorem 11 and Remark 12 | The original dictatorship example works. The revision learns the dictator in at most $\lceil\log_2 n\rceil$ observations, crediting the related halving idea in [Ghasemi et al., Lemma 1](https://arxiv.org/html/2611.25709v1). The factorial example is confined to a different valuation timing and now gives explicit strict utilities. |
| Theorem 13 | In the original last pass a fresh base was accepted, then the proof used the old incumbent's cost in Metric I. The claimed final-time inequality did not follow as written. There was also no last stage for $k=0$. The revised proof uses terminal-only resets, consistent tie orders and a final blind stream in both metrics. This changes the lower bound from $5-2/(k+1)$ to $5-2/(2k+1)$. |
| Theorem 16 | The sublinear-delay reduction is sound with the revised construction. The dates for the potential calculation must be recomputed with padding in place. A pad preserves the incumbent but may change the rule's private state. The statement is a limit as the horizon grows. |
| Theorem 17, Proposition 18, Corollary 19 | New long-delay upper bound $4-3/n$, two examples showing sharpness for the specified rule and its fixed-probability class, and a public single-look upper bound. The exact optimum for unrestricted long-delay voting remains unknown here. |

## The most important objections

**Could the hidden-time attack simply be a fixed schedule in disguise?** For each rule, the adversary picks a date using the distribution of its first departure from candidate one. The rule receives no notice of that date. The proof compares two attacks against the same rule. A rule that knows the observation date can use different behaviour at different dates. In that game the common-distribution argument cannot choose the date after fixing a single date-independent rule.

**Does the proof change the utilities retroactively?** The welfare prefix spends only small utilities until the chosen date. Decisions to concentrate or spread residual utility are made before the current decision using only earlier signals. Every branch completes each voter to unit sum. This is stronger than choosing an ordinal stream first and assigning a favourable utility representation after the vote.

**Can an adversary condition away the rule's random protection?** Yes, a look may select precisely such histories. For the counter rule in Theorem 9 the proof charges the entire probability of the first look at an active designation. It only uses the fixed-stream record lemma in an interval starting free of previous active observations, conditional on the full entry history. Future draws remain fresh. In Theorem 9, a record of value at least $1/r$ cannot be followed by $r$ strict improvements. A designation started on it lasts forever, which prevents double counting across intervals. The final review corrected a preliminary parameter choice by including the look budget in $p=1/(2nkr^2)$. Both $knrp=1/(2r)$ and the resulting rate are now explicit.

**Does the metric proposer know private state?** No. The proof calculates deterministic dates from an unconditional distribution, including the probability of reaching each stage. A look reveals a labelled incumbent whose type the proposer already knows. The hypothetical choice against one opposing voter is an analysis variable. The line comparison replays complete previous rankings as ties, uses the same allowed signals and never modifies distances within a realized play.

**Why can the two metrics induce the same ballots?** Within a stage the possible pairs of level and secondary value are $(\alpha,3),(\alpha+2,3),(\alpha+2,5),(\alpha+4,5)$. They are ordered in both coordinates. At a reset, a tie under one metric and a strict improvement under the other both select the new base. Full rankings would also expose comparisons with eliminated candidates. That qualification is essential.

**Can the second dictator go back to an earlier choice?** No. If a suffix candidate is optimal, it is available to the second dictator. If the optimum is in the prefix, the second dictator can compare against only the inherited incumbent. These cases have different estimates in Theorem 17. The finite-$n$ refinement uses zero diagonal terms in the sum of voter distances and permits a separate check for an empty prefix-optimal group. The example with a fixed stream reaches $4-3/n$ for this rule alone. A different rule can improve on those particular examples.

## Literature and priority

I searched public web and scholarly preprint results through **20 December 2026**. Queries included the original title, both online-voting paper titles, author and citation combinations, and combinations of online candidate arrivals, incumbent–challenger, utilitarian distortion, adaptive adversary, delayed feedback, observation budget, public checkpoint, pairwise metric distortion, preemption, ordinal secretary and voting. I also searched for follow-ups indexed since the two November preprints, including arXiv and OpenReview results. I read the relevant model definitions, theorem statements, proof constructions and open questions in the two closest preprints. I checked bibliographic identifiers for the retained background references.

**Priority assessment.** I did not locate an earlier public statement of the revised feedback separations, the adaptive randomized unit-sum order under the stated commitments, or the two delay results in these exact models. This finding is provisional. The closest papers are recent, search indexes can lag, different terminology can hide matches, and private submissions cannot be excluded. No claim of being first is required in the manuscript.

| Source | Already present | What the revision contributes relative to that source |
|---|---|---|
| [Ghasemi, Seddighin and Seddighin, *Distortion in Online Voting*, v1, 19 Nov 2026](https://arxiv.org/html/2611.25709v1) | Unit-sum online welfare, the fixed-stream randomized upper bound $O(\sqrt{m\log m})$, deterministic hard instances including halving, and a regularity-based offline-to-online transformation. The model and the text preceding Lemma 4 make independence of the stream explicit. | Utility commitments along adaptive histories, the hidden target coupling, the fixed-budget theorem, public versus hidden separation and delay bounds. The fixed-electorate one-look theorem does **not** close their worst-electorate oblivious logarithmic gap. |
| [Fujii, Oh and Sakaue, *Stay or Switch? Metric Distortion with Online Candidate Arrivals*, v1, 23 Nov 2026](https://arxiv.org/html/2611.30683v1) | The adaptive metric ratio of expectations. Proposition 3.8 and Theorems 3.10, 3.11 and 3.13 give the pairwise endpoints, with the line replay, drift method and indistinguishable-metric idea. Proposition 4.8 learns a persistent dictator from a single winner. The conclusion points to utilitarian extensions. | Limited-feedback stages, the terminal reset and final stream, the public versus hidden separation, and delayed-feedback guarantees. The persistent dictator attack and the potential method should be credited to this source. |
| [Boutilier et al.](https://doi.org/10.1016/j.artint.2015.06.003) and [Ebadian et al.](https://doi.org/10.1145/3490486.3538339) | The offline randomized unit-sum benchmark has order $\sqrt m$ in the worst case over electorates. | The same exponent for one hidden look holds even for two voters. The offline lower bound alone does not imply that. |
| [Vitter](https://doi.org/10.1145/3147.3165) and [Ben-Eliezer and Yogev](https://doi.org/10.1145/3375395.3387643) | Reservoir sampling and adaptive robustness of representative sampling. | The use of the reservoir recurrence is elementary. The welfare question asks for one irreversible winner against a changing benchmark. The sampling literature is context, not evidence of priority. |

## Status of the five questions in the supplied draft

1. **An electorate-independent constant below one.** Resolved under the paper's assumptions. The explicit rule gives at most $0.916m$ for every $m\ge2$, with asymptotic coefficient $0.8362878378\ldots$. The sharp coefficient is unknown.
2. **Few welfare observations and delays.** Resolved up to constants for every fixed positive look budget and for every delay with fixed $n$. The dependence on growing $k$ and on $n$ is not sharp.
3. **A single metric look.** The hidden-time interval has narrowed to $[13/3,5]$ for pairwise ballots. The public-time upper bound is $4$. A strict upper bound below five for a hidden time is still open here.
4. **Linear metric delays.** For at least half the horizon, the proposed rule guarantees $4-3/n$. Its guarantee is tight for that rule. The optimal unrestricted value, and the intermediate range below half the horizon, remain unresolved.
5. **Full-ranking adaptive metric voting.** The interval $[3,2+\sqrt5]$ in the [conclusion of Fujii et al.](https://arxiv.org/html/2611.30683v1#S5) remains. The public checkpoint improves the upper bound for a restricted adversary. It does not establish that an observation forces distortion above three with full rankings.

**Recommended next problem.** For two voters, can the upper bound remain $O(\sqrt m)$ with a constant independent of $k$ for some unbounded range of look budgets? The example after Lemma 8 shows exactly where the fresh-bit construction loses a factor exponential in the budget. Its failure concerns matching a particular sequence of observations. A stronger analysis could instead charge welfare collected even after a mismatch, or use a different rule. A separate question is whether one and two looks differ in their optimal leading constants.

## Reproduction and limits of the tests

The included source compiles with pdfLaTeX. The two exact scripts use Python 3.10 or later. The optional linear programs need NumPy and SciPy. Commands assume the directory containing the manuscript.

~~~sh
pdflatex -no-shell-escape -halt-on-error paper.tex
pdflatex -no-shell-escape -halt-on-error paper.tex
python3 verify_welfare.py
python3 check_hidden_looks.py
python3 check_long_delay.py
~~~

The checks were run with Python 3.11 and SciPy 1.10.1. Saved outputs accompany the scripts.

- The exact script evaluates all binary switch histories for the specified attacks at $3\le m\le10$, and a selection of delayed attacks at $4\le m\le10$. It uses two bloc rows with electorates of sizes two and three, and four rule implementations. It reproduces Table 2 and checks 400 coupling equalities, 8,192 full-feedback and 11,776 delayed history/target combinations.
- It checks 28 single-look size/rule combinations, 18,132 short fixed record prefixes, 14,850 parameter choices for several looks, 3,576 metric child transitions and 1,298 dictator pairs across the two sharpness examples.
- The hidden-look script exhausts 39,345 combinations of baseline record patterns and budgets through nine arrivals, with up to three looks. It minimizes a sufficient-event probability over dates and adaptive continuations by dynamic programming. After a mismatch it even allows future record sequences that may exhaust a voter's remaining utility too early, making the test conservative. The smallest probability with two looks is $1/8$ from six arrivals onward in this range. The script also verifies the explicit sharpness instance on 4,092 bit strings for $k=1,\ldots,10$, 72 mixture cancellations, seven finite lower-bound comparisons and the rational certificate for Section 3.2.
- The independent numerical check maximizes relaxed cost bounds over common voter distances and feasible distance vectors for the prefix and stream optima. Each $2\le n\le12$ is tested with every possible size of the prefix-optimal group, giving 88 linear programs. The largest relaxed value for each $n$ agrees with $4-3/n$ to displayed precision. The programs use floating point. They do not enumerate all voting rules or prove the theorem.
- The LaTeX build was checked for unresolved cross-references and layout warnings. Rendered pages were inspected. No external paper was submitted or posted.

Before submission, the highest-priority independent checks are the pre-offer stopping argument in Lemma 15 and Theorem 13, the conditioning in Theorem 7, Lemma 8 and Theorem 9, and the finite-electorate averaging in Theorem 17. A human author should confirm authorship, responsibility for the proofs and the disclosure required by the target venue. Recheck public priority immediately before a public release.
