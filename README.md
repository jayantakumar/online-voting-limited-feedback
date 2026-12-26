# Online Voting with Limited Adversarial Feedback

**Zeno Sama** · Working paper · Sixth revision · 26 December 2026

**[Read the paper online](https://jayantakumar.github.io/online-voting-limited-feedback/)** · [PDF](https://jayantakumar.github.io/online-voting-limited-feedback/paper.pdf) · [GitHub Markdown](paper.md) · [Offline HTML](paper.html) · [LaTeX](paper.tex) · [Review notes](REVIEW.md) · [Citation](CITATION.cff)

How much can an adversary influence an election by seeing who is winning? This paper studies **welfare distortion in online voting**, a problem in computational social choice and online algorithms. Candidates arrive one at a time. The voting rule must keep the current winner or switch to the newcomer. Every rejection is final. An adaptive adversary can use observations of the winner to choose future candidates.

**Even one observation can change the answer.** With two voters and a publicly announced observation time, a randomized rule can guarantee at least a quarter of the expected welfare of the best candidate. If the proposer can choose the observation time in secret, the best worst-case guarantee falls as the inverse square root of the number of candidates. A second hidden observation doubles the leading term of welfare distortion.

[Problem statement](#problem-statement) · [Worked example](#worked-example) · [Welfare results](#welfare-distortion-results) · [Growing budgets](#how-many-hidden-observations-change-the-growth-rate) · [Metric results](#metric-distortion-with-pairwise-ballots) · [Open problems](#open-problems) · [Reproduce the checks](#reproduce-the-checks)

## Problem statement

Consider a committee that can hold one provisional booking for a meeting venue. It can switch when a new venue becomes available, but it loses the previous booking. A supplier who sees the current booking can tailor later offers to the committee's earlier decisions. How well can the committee choose if it knows how often the supplier can check, but never learns when a check happens?

In the [formal model](paper.md#sec-model), the supplier plays the role of the adversarial proposer. The committee uses a randomized voting rule to maximize its guaranteed share of the best possible welfare.

- **Voters and candidates.** There are $n\ge 2$ voters and $m\ge 2$ candidates. At each round the rule sees every voter's strict ranking of all candidates that have arrived. It knows the horizon and the feedback budget or delay.
- **Ordinal rankings and unit-sum utilities.** Each voter assigns distinct, nonnegative utilities that sum to one over the full sequence. The proposer commits to each candidate's utilities before the rule decides. The rule sees the rankings but never the utility values.
- **Feedback.** One observation, or *look*, reveals only the current winner. The proposer knows the rule but cannot see its private random bits. An observation after round $s$ reveals the incumbent before the next candidate arrives. Public observation dates are announced in advance. Hidden dates can be fixed secretly in advance or chosen in response to earlier observations.
- **Objective.** Social welfare is the sum of voters' utilities. On each realized sequence, $\mathrm{OPT}$ is the highest welfare of any candidate that arrived, including discarded candidates. $\mathrm{ALG}$ is the welfare of the final winner.

A rule's **utilitarian distortion** is the smallest factor $D$ such that every allowed proposer satisfies

~~~math
\mathbb{E}[\mathrm{OPT}]\le D\,\mathbb{E}[\mathrm{ALG}].
~~~

The two expectations use the same distribution of realized sequences. A smaller factor is better. For example, distortion at most four guarantees at least one quarter of the expected optimum. Write $U_k(n,m)$ for the best distortion achievable with at most $k$ hidden observations.

## Worked example

Suppose a voting rule chooses one of two voters uniformly at random and always keeps that voter's favourite so far. This is **persistent random dictatorship**. The proposer observes the winner after round two. Because the two voters disagree about A and B, this reveals which voter controls the choice. The proposer then selects one of the two continuations below.

| Candidate and timing | Voter 1 utility | Voter 2 utility | Welfare |
| --- | ---: | ---: | ---: |
| A, first | 0.30 | 0.10 | 0.40 |
| B, second | 0.10 | 0.30 | 0.40 |
| C, third if A won round two | 0.25 | 0.55 | 0.80 |
| D, fourth if A won round two | 0.35 | 0.05 | 0.40 |
| C, third if B won round two | 0.55 | 0.25 | 0.80 |
| D, fourth if B won round two | 0.05 | 0.35 | 0.40 |

If A wins round two, voter 1 rejects C because she prefers A, then switches to D. If B wins, voter 2 does the same. In both sequences each voter's utilities sum to one. The rule always chooses D, so its welfare is 0.40 while the best candidate, C, has welfare 0.80.

If the proposer committed to either sequence before the random draw, the rule would choose C half the time and D half the time. Its expected welfare would be 0.60. **One observation raises the ratio on this example from 4/3 to 2.**

This example explains the vulnerability of one rule. [Theorem 7](paper.md#thm-one) proves a lower bound that applies to **every** randomized rule.

## Welfare distortion results

For a fixed electorate, any fixed positive number of hidden observations gives square-root growth in distortion. Publicly scheduled observations keep the loss bounded independently of the number of candidates when the budget is fixed. Full feedback gives linear growth.

The [welfare bounds](paper.md#tab-summary) below use $m$ candidates. A subscript on $\Theta$ lists the parameters on which the implicit constants may depend.

| What the proposer learns | Best achievable welfare distortion | Proof |
| --- | --- | --- |
| No feedback about the winner | At most $n$ for a fixed stream | [Remark 1](paper.md#rem-obl) |
| At most $k$ observations on a public schedule | At most $\min\lbrace m,n(k+1)\rbrace$ | [Theorem 10](paper.md#thm-wdelay) |
| Any fixed positive number $k$ of hidden observations | $\Theta_{n,k}(\sqrt m)$ | [Theorem 7](paper.md#thm-one) |
| Past winners with a delay of $d$ rounds | $\Theta_n(\lceil m/(d+1)\rceil)$ | [Theorem 10](paper.md#thm-wdelay) |
| Every winner before the next arrival | $\Theta(m)$ | [Theorem 2](paper.md#thm-main) |

For full feedback and an even number of voters, the asymptotic lower coefficient is about 0.31784. The upper coefficient is about 0.83629 uniformly over electorate sizes, and improves to 0.75 for two voters.

### Sharp constants for two voters

For one and two hidden observations, [Theorem 7, equation (5)](paper.md#equation-5) determines the leading constants exactly.

~~~math
\lim_{m\to\infty}\frac{U_1(2,m)}{\sqrt m}=\sqrt 2,\qquad
\lim_{m\to\infty}\frac{U_2(2,m)}{\sqrt m}=2\sqrt 2.
~~~

The leading terms are therefore $\sqrt{2m}$ and $\sqrt{8m}$. The doubling is asymptotic. The exact values for finite horizons remain open. Both constants hold even when the proposer must choose the hidden dates before play and can adapt only its offers.

In the two-look lower bound, the first observation tells the proposer which voter to oppose. A second observation can test whether the rule still holds the same candidate. The proof uses [four disjoint ways to retain a valuable candidate for each voter](REVIEW.md#priority-checks) to force the larger constant.

## How many hidden observations change the growth rate?

For any fixed electorate of at least two voters, [Theorem 9](paper.md#thm-many) answers two questions about a budget $k$ that can grow with $m$.

- **When does distortion outgrow the square root of the number of candidates?** Exactly when $k$ tends to infinity. Even $k=\lceil\log_2\log_2 m\rceil$ gives distortion of order $\sqrt{m\log m}$.
- **When does the exponent increase by a fixed amount?** Distortion eventually reaches at least $m^{1/2+\epsilon}$ for some fixed $\epsilon\gt 0$ exactly when $k=\Omega(\log m)$.

The formula changes at $k_0=(\log_2 m)/3$. The constants below are uniform in the horizon and the observation budget for fixed $n$.

| Hidden observation budget | Optimal order of welfare distortion |
| --- | --- |
| $1\le k\le k_0$ | $\Theta_n(2^{k/2}\sqrt m)$ |
| $k_0\lt k\lt m$ | $\Theta_n(m^{2/3}(1+k-k_0)^{1/3})$ |

A bounded number of extra observations above the threshold leaves the order at $m^{2/3}$. At $k=\lceil 2k_0\rceil$ it becomes $m^{2/3}(\log m)^{1/3}$. When the budget is proportional to the number of candidates, distortion grows linearly.

The lower bounds already hold for secretly fixed dates. The upper bounds allow adaptive dates. If the electorate also grows, the upper and lower bounds in Theorem 9 differ by a factor of order $n$ before applying the universal cap of $m$.

### Why hiding the dates matters

With a public schedule, the rule can divide the election into blocks between observations and draw a fresh voter without the proposer seeing the intermediate choices. With a hidden schedule, the same rule must be prepared for a check at any round.

The [lower-bound proof](paper.md#sec-growing) constructs many possible valuable arrivals. Different tests force the rule to reserve probability for mutually exclusive ways of retaining them. The upper bound combines a rule that accepts every new favourite of any voter with a rule that tracks one randomly chosen voter's new favourites. It groups those arrivals together because, once a voter assigns a candidate high utility, her remaining budget limits how many better candidates can still arrive.

## Metric distortion with pairwise ballots

[Section 5](paper.md#sec-metric) studies a different objective. Each voter prefers the closer candidate in a metric space. The rule sees only comparisons between the incumbent and challenger. At **every round**, the rule must bound the expected total distance from the winner to the voters relative to the expected minimum total distance among all candidates seen so far.

- **Public versus hidden timing.** A single public look permits distortion at most $4-3/n$. One hidden look forces at least $13/3$ in the worst case over electorate sizes and horizons. The hidden-time lower bound uses the restriction to pairwise ballots. [Corollary 19](paper.md#cor-public)
- **Multiple hidden looks.** The optimal worst-case guarantee $D_k$ satisfies $5-2/(2k+1)\le D_k\le 5$. [Theorem 13](paper.md#thm-klooks)
- **Delayed feedback.** For a horizon of $T$ rounds, the worst-case optimum over electorates tends to five when $d=o(T)$. A delay of at least $\lfloor T/2\rfloor-1$ permits distortion at most $4-3/n$. [Theorem 16](paper.md#thm-delay) and [Theorem 17](paper.md#thm-long)

## Open problems

The [open questions](paper.md#section-6) include the sharp constant for two voters and three or more hidden observations, the dependence on electorate size, and the exact cost of full feedback. For pairwise metric voting, the optimum with one hidden observation is still between $13/3$ and $5$.

## Paper, related work and citation

Zeno Sama (2026). *[Online Voting with Limited Adversarial Feedback](https://jayantakumar.github.io/online-voting-limited-feedback/)*. Working paper, sixth revision. [Machine-readable citation](CITATION.cff).

This paper connects the fixed-stream welfare model in [Distortion in Online Voting](https://arxiv.org/abs/2611.25709) with the adaptive adversary studied in [Stay or Switch? Metric Distortion with Online Candidate Arrivals](https://arxiv.org/abs/2611.30683). The [literature notes](REVIEW.md#literature-and-priority) describe the overlap and the scope of the priority search.

This AI-assisted working paper awaits independent human verification. The [review notes](REVIEW.md) explain what the finite checks establish and which proof steps deserve particular scrutiny.

The [GitHub edition](paper.md) includes the proofs, cross-references, tables, and figure. For offline reading, download [paper.html](paper.html) using **Download raw file** and open it in a modern browser. All three editions are generated from [paper.tex](paper.tex).

## License and attribution

- **Paper and figures.** Zeno Sama licenses the manuscript, its reading editions, original illustrations and accompanying research notes under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) ([license text](LICENSE)). You may share and adapt this material, including commercially. Give credit, link to the license and indicate any changes.
- **Code.** The verification scripts, build tools and HTML reader code use the [MIT License](LICENSES/MIT.txt). Retain the copyright and permission notice when redistributing copies or substantial portions of the software.

Third-party material retains its own terms. Suggested attribution for the paper follows.

> Zeno Sama, [*Online Voting with Limited Adversarial Feedback*](https://jayantakumar.github.io/online-voting-limited-feedback/), sixth revision (2026). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Reproduce the checks

Run from the repository root with Python 3.10 or later and Make. The [verification scripts](checks/) use the standard library for the exact checks. They compare fresh output with [welfare and metric checks](checks/expected/verification.txt), [hidden looks](checks/expected/hidden_looks.txt), [two-voter constants](checks/expected/two_voters.txt), and [growing budgets](checks/expected/growing_looks.txt).

~~~sh
make check
~~~

The optional [long-delay relaxation](checks/expected/long_delay.txt) uses floating-point optimization. The pinned dependencies were tested with Python 3.11.

~~~sh
python3.11 -m venv .venv
.venv/bin/python -m pip install -r checks/requirements.txt
make check-long PYTHON=.venv/bin/python
~~~

These finite checks support proof review. The [review notes](REVIEW.md) explain their limits and list the remaining questions.

## Rebuild the editions

Use a TeX distribution with pdfLaTeX, LaTeX, TikZ, standalone, Latin Modern, microtype and dvisvgm. The reading editions also require Python 3.10+, Node.js and npm. Make installs KaTeX 0.16.22 locally under `build/reader` on the first build.

~~~sh
make pdf             # Compile to build/paper.pdf for inspection
make paper           # Refresh the tracked PDF, Markdown, SVG and standalone HTML
make check-editions  # Rebuild in build/ and compare all four files without replacing them
~~~

After a manuscript change, run `make paper` followed by `make check-editions` and commit the regenerated editions with the source. The check compares bytes, including the PDF. The Makefile fixes the build time and time zone, and the renderer sorts the SVG glyph definitions. A different TeX, font or dvisvgm version can still change the bytes. This revision was built with TeX Live 2022 and KaTeX 0.16.22. [The renderer](tools/render.py) supports this paper's LaTeX conventions and uses the PDF build's labels and bibliography numbers. Extend it when adding new environments. Check the GitHub preview and the offline file before circulation.

## Publish the reading edition

GitHub Pages serves the [full paper](https://jayantakumar.github.io/online-voting-limited-feedback/) from the root of the master branch. The [entry page](index.html) includes the standalone HTML at build time. The site serves the same [PDF](paper.pdf) and lists the canonical article in its [sitemap](https://jayantakumar.github.io/online-voting-limited-feedback/sitemap.xml). Update the [reader template](tools/reader.html) or [renderer](tools/render.py) for layout and metadata changes, then rebuild the editions as above.
