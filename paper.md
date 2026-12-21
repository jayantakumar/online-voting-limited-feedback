# Online Voting with Limited Adversarial Feedback

Anonymous working paper · 21 December 2026 · Third revision

[PDF](paper.pdf) · [HTML for download](paper.html) · [LaTeX](paper.tex) · [Review notes](REVIEW.md)

## Contents

- [Abstract](#abstract)
- [1  Introduction](#section-1)
- [2  Model](#sec-model)
- [3  Utilitarian distortion against adaptive adversaries](#section-3)
  - [3.1  Reservoir rules](#section-3-1)
  - [3.2  An improvement uniform in the electorate size](#section-3-2)
  - [3.3  The attack](#sec-attack)
  - [3.4  Proof of the lower bounds](#section-3-4)
  - [3.5  The exact limit for the two-bloc construction](#section-3-5)
- [4  Welfare with limited feedback](#sec-limited)
  - [4.1  A fixed number of hidden observations](#sec-fixed)
  - [4.2  When the number of observations grows](#sec-growing)
  - [4.3  Delayed feedback and public disclosure times](#section-4-3)
  - [4.4  Two further effects of feedback](#section-4-4)
- [5  Metric distortion with pairwise ballots](#sec-metric)
  - [5.1  A bounded number of looks](#section-5-1)
  - [5.2  Observation delays](#section-5-2)
- [6  What remains open](#section-6)
- [References](#references)

<a name="abstract"></a>

## Abstract

An online voting rule must keep the incumbent or replace it with the newcomer. How much does a proposer gain by seeing past decisions? With strict rankings and unit-sum utilities committed on arrival, we show that one observation at a hidden time forces welfare distortion $`\Omega(\sqrt m)`$ for $`m`$ arrivals, even with two voters. For $`n\ge2`$ voters and any budget of $`k\ge1`$ hidden observations we give an upper bound $`\min\{m,O(n2^{k/2}\sqrt m)\}`$. For fixed $`n`$, the optimal distortion has order $`2^{k/2}\sqrt m`$ through $`k\le(\log_2 m)/3`$, and order $`m^{2/3}k^{1/3}`$ for $`m^{1/4}\le k\lt m`$. Thus the ratio to $`\sqrt m`$ diverges exactly when $`k`$ tends to infinity. A fixed increase in the exponent requires and is implied by $`k=\Omega(\log m)`$. Publicly scheduled observations permit distortion at most $`n(k+1)`$. Full feedback gives $`\Theta(m)`$ with an upper bound of $`(0.83629+o(1))m`$. A delay of $`d`$ rounds gives $`\Theta_n(\lceil m/(d+1)\rceil )`$. With metric costs and pairwise ballots, a single public observation or a delay of half the horizon permits $`4-3/n`$. In the worst case over electorates and horizons, $`k`$ hidden observations force at least $`5-2/(2k+1)`$. Under sublinear delays the worst case over electorates tends to $`5`$ as the horizon grows.

<a name="section-1"></a>

## 1  Introduction

A committee considers proposals one at a time. A proposal that loses a vote cannot be reinstated. The proposer of the next alternative may learn the current decision immediately, only after a delay, or on a single occasion of its choosing. The committee sees rankings but cannot measure the strength of preferences. We ask how the timing of disclosure affects its ability to choose well.

Two recent papers study this online voting model. Ghasemi, Seddighin and Seddighin &#91;[7](#bib-gss26)&#93; obtain randomized utilitarian distortion $`O(\sqrt{m\log m})`$ for an order and utility profile fixed in advance. Their randomized analysis expressly assumes independence of the rule's coins from the stream. Fujii, Oh and Sakaue &#91;[6](#bib-fos26)&#93; allow the proposer to adapt to previous decisions under metric preferences. They identify utilitarian distortion under these feedback regimes as future work. We study that problem and interpolate between their information regimes.

#### An observation can matter even with two voters.

Without feedback, following a uniformly chosen voter's favourite guarantees welfare distortion at most $`n`$. One publicly scheduled disclosure permits at most $`2n`$. If only the proposer knows when it will observe the incumbent, one disclosure raises the optimal distortion to order $`\sqrt m`$ for fixed $`n`$. Could a second observation raise the exponent again? We show that even an adaptively timed second observation leaves the exponent unchanged. For two voters and two observations we obtain

```math
\sqrt{m/2}-O(\log m)\ \le\ U_2(2,m)\ \le\ \frac{\sqrt{225+64m}-13}{2}.
```

The same order holds for every fixed positive observation budget. Theorem [9](#thm-many) determines when this changes. For example, $`\lceil \log_2\log_2 m\rceil`$ hidden looks raise the order to $`\sqrt{m\log m}`$, while $`\lfloor (\log_2 m)/3\rfloor`$ raise it to $`m^{2/3}`$. Table [1](#tab-summary) records the dependence on the parameters.

<a name="tab-summary"></a>

| Feedback to proposer | Lower bound | Upper bound |
| --- | --- | --- |
| None | $`\Omega(\min\{n,\sqrt m\})`$ | $`\min\{n,O(\sqrt{m\log m})\}`$ |
| $`k`$ public times | $`\Omega(\min\{n,\sqrt m\})`$ | $`\min\{m,n(k+1)\}`$ |
| One hidden time | $`\Omega(\sqrt m)`$ | $`\min\{m,O(n\sqrt m)\}`$ |
| Two hidden times, $`n=2`$ | $`\sqrt{m/2}-O(\log m)`$ | $`4\sqrt m+O(1)`$ |
| $`1\le k\le(\log_2 m)/3`$ hidden | $`\Omega(2^{k/2}\sqrt m)`$ | $`\min\{m,O(n2^{k/2}\sqrt m)\}`$ |
| $`m^{1/4}\le k\lt m`$ hidden | $`\Omega(m^{2/3}k^{1/3})`$ | $`\min\{m,O(nm^{2/3}k^{1/3})\}`$ |
| Delay $`d`$, $`R=\lceil m/(d+1)\rceil`$ | $`\Omega(R)`$ | $`\min\{m,nR\}`$ |
| Full feedback, $`n`$ even | $`(\kappa-o(1))m`$ | $`(\rho+o(1))m`$ |

**Table 1.** Optimal randomized welfare distortion for $`n\ge2`$. See Theorem [9](#thm-many) for intermediate budgets. With no feedback the worst-case lower bound over electorates is $`\Omega(\sqrt m)`$ &#91;[4](#bib-bchlps15)&#93; and the fixed-stream upper bound uses &#91;[7](#bib-gss26)&#93;. See Remark [1](#rem-obl) for small electorates. Here $`\kappa\simeq0.31784`$ and $`\rho\simeq0.83629`$. For $`n=2,3`$ the first bound in Theorem [2](#thm-main)(a) improves the full-feedback upper coefficient to $`3/4,5/6`$ respectively. For odd $`n`$, multiply the last lower bound by $`(n-1)/(n+1)`$.

#### How the arguments work.

For the hidden-time lower bound we track the first departure from the initial candidate. A rule that leaves too quickly can miss a valuable first arrival. A rule that stays too long gives the proposer an opportunity to observe it and place a valuable challenger just when switching is unlikely.

Our upper bound compares two ways to vote. Usually the rule takes every new candidate ranked first by someone. Occasionally it singles out a random voter and flips a coin at each of that voter's new favourites. In the latter mode it can reproduce every observed decision of the usual mode until a valuable arrival, then preserve the voter's utility despite changes in the continuation. Each interval between observations requires at most one favourable coin. The probability loss thus depends only on the number of observations, regardless of interval length.

With full feedback the proposer can always favour the bloc opposite to the incumbent. A coupling turns the probabilities of retaining different high-value arrivals into disjoint probabilities in a single process.

For metric costs the objective is a guarantee at every round. We adapt the constructions of Fujii et al. &#91;[6](#bib-fos26)&#93; to a bounded number of observations. Each stage of the construction ends with either a costly incumbent or a unanimous move to a new base. A final stage with no further observation accounts for the cost *after* the last move. A single random decision to redraw the dictator at a known split gives an upper bound of $`4-3/n`$ for both long delays and a publicly scheduled look. The worst case over all electorates and horizons is therefore at most $`4`$, below the $`13/3`$ lower bound for one hidden look in that setting.

#### Related work.

Distortion measures the loss from using ordinal information in a cardinal objective &#91;[8](#bib-pr06), [2](#bib-afsv21)&#93;. In offline unit-sum voting the optimal randomized distortion has order $`\sqrt m`$ in the worst case over electorates &#91;[4](#bib-bchlps15), [5](#bib-ekps22)&#93;. The metric model goes back to Anshelevich et al. &#91;[1](#bib-abeps18)&#93;. Online, the oblivious and adaptive pairwise metric optima are respectively $`3`$ and $`5`$ &#91;[6](#bib-fos26)&#93;. Their results concern the endpoints of the feedback range. The deterministic welfare lower bound of order $`mn`$ in &#91;[7](#bib-gss26)&#93; uses a power-of-two electorate and $`m\ge\log_2 n+2`$. Our lower bounds apply to randomized rules. Reservoir sampling &#91;[9](#bib-vit85)&#93; supplies a useful baseline. Ben-Eliezer and Yogev &#91;[3](#bib-bey20)&#93; study adaptive sampling for a different objective, the representativeness of a sample.

<a name="sec-model"></a>

## 2  Model

There are $`n\ge2`$ voters and a public horizon of $`m\ge2`$ candidates. Candidate $`c_t`$ is labelled only by its arrival time. At time $`t`$ the proposer, called the adversary, fixes the nonnegative utilities $`u_v(c_t)`$ of all voters $`v`$ before the rule acts. The rule sees each voter's strict ranking of the prefix and all its previous observations and choices. It never sees utilities. It sets $`x_1=c_1`$ and subsequently $`x_t\in\{x_{t-1},c_t\}`$. Discarded candidates never return. On every possible path, each voter has distinct utilities and $`\sum_t u_v(c_t)=1`$. A *record* for a voter is an arrival ranked first in its prefix.

Write $`\mathrm{SW}(c)=\sum_v u_v(c)`$, $`\mathrm{OPT}=\max_{t\le m}\mathrm{SW}(c_t)`$ and $`\mathrm{ALG}=\mathrm{SW}(x_m)`$. A rule's welfare distortion is the least $`D`$ for which

```math
\mathbb{E}[\mathrm{OPT}]\le D\,\mathbb{E}[\mathrm{ALG}]
```

against every allowed adversary. This compares expectations under the same distribution of realized streams. Taking the expectation of a pathwise ratio would define a different objective. Write $`U_k(n,m)`$ for the infimum of this distortion over randomized rules facing at most $`k`$ hidden observations. We suppress $`n,m`$ when clear. Subscripts in asymptotic notation indicate which parameters the implicit constants may depend on, as in $`\Theta_n`$ and $`\Theta_{n,k}`$. For $`n=1`$ keeping the voter's favourite attains $`1`$.

#### Feedback.

The adversary knows the rule and all its own previous choices. It has no access to the rule's private random bits. Its only signal about those bits comes from observing the identities of incumbents.

- An oblivious adversary receives no signals. A fully adaptive adversary sees $`x_1,\ldots,x_{t-1}`$ before choosing $`c_t`$.

- A *look* after round $`s`$ reveals $`x_s`$ alone, before round $`s+1`$. At most $`k`$ looks are permitted. Their times may depend on earlier signals and the adversary's coins. They are hidden from the rule unless a fixed public schedule is specified.

- With delay $`d\ge0`$ the adversary sees $`x_1,\ldots,x_{t-1-d}`$ before $`c_t`$, an empty list if $`t-1-d\lt 1`$.

The rule knows $`n`$, $`m`$ and which feedback model applies. In the limited-feedback models it also knows the budget $`k`$ or the delay $`d`$, as applicable. A public schedule supplies the dates in advance. Under hidden observation the rule receives no notice of the dates or of how many looks have been used. In the metric model the public horizon is denoted by $`T`$.

An adversary can be randomized independently of the rule. Fixing its seed gives a deterministic strategy, so any inequality between the two expectations valid for every such strategy also holds for their mixture. The rule can also be run from a single random seed. Section [5](#sec-metric) changes the ballots and the objective but retains these feedback conventions.

<a name="rem-obl"></a>

#### Remark 1 (No feedback)

Persistent random dictatorship chooses a uniform voter and follows that voter's records from the start. On a fixed stream, $`\mathbb{E}[\mathrm{ALG}]\ge n^{-1}\sum_v\max_t u_v(c_t)\ge\mathrm{OPT}/n`$. Under feedback the stream can depend on the chosen voter.

For completeness, the group construction behind the offline lower bound &#91;[4](#bib-bchlps15), Theorem 3.2&#93; also gives an electorate-sensitive bound here. Let $`b_0=\min\{n,\lfloor \sqrt m\rfloor \}`$ and split voters as evenly as possible into $`b_0`$ groups with distinct favourite candidates. Fix strict rankings and a fixed order. Some group's favourite wins with probability at most $`1/b_0`$. Give its $`a_0`$ supporters utility tending to $`1`$ for it, and let every other voter's utilities approach $`1/m`$ while preserving strict orders. That group's utilities for all other candidates approach zero. The rule's distribution is unchanged, so its distortion is at least

```math
\left(\frac1{b_0}+\frac{n-a_0}{ma_0}\right)^{-1} \ge b_0/3,
```

using $`a_0\ge n/(2b_0)`$ and $`b_0^2\le m`$. The same fixed stream is allowed under any public schedule.

<a name="section-3"></a>

## 3  Utilitarian distortion against adaptive adversaries

<a name="thm-main"></a>

#### Theorem 2

For every $`n\ge2`$, the optimal distortion of randomized rules against adaptive adversaries is $`\Theta(m)`$. The following quantitative bounds hold.

**(a)** The optimum is at most

```math
\min\left\{m\left(1-\frac1{2n}\right)+\frac1{2n-1},\ \frac{1-\gamma}{1-\gamma^{1/m}}\right\}.
```

Here $`\gamma=0.6915`$. The second expression is at most $`0.916m`$ for every $`m\ge2`$, and is $`(\rho+o(1))m`$ with $`\rho=(1-\gamma)/\ln(1/\gamma)=0.83628\ldots`$.

**(b)** Let $`a=\lfloor n/2\rfloor`$ and $`b=\lceil n/2\rceil`$. Every rule has distortion at least $`\frac ab\cdot\frac{M(m-M)}{m}`$ for every integer $`1\le M\le m-1`$. In particular it is at least $`\frac{m^2-1}{4m}`$ for even $`n`$, and at least $`\frac{n-1}{n+1}\cdot\frac{m^2-1}{4m}\ge\frac{m^2-1}{8m}`$ for odd $`n`$.

**(c)** For even $`n`$, every rule has distortion at least $`(\kappa-o(1))\,m`$ as $`m\to\infty`$, uniformly in $`n`$ and in the rule, where $`\kappa=1/y=0.3178\ldots`$ and $`y\gt 1`$ solves $`y-\ln y=2`$. For odd $`n`$ the same holds with the extra factor $`\frac{n-1}{n+1}`$.

<a name="section-3-1"></a>

### 3.1  Reservoir rules

The *reservoir rule* switches to $`c_t`$ with fresh probability $`1/t`$. The *Pareto-reservoir rule* overrides this coin whenever the comparison is unanimous, choosing the unanimously preferred option.

<a name="lem-res"></a>

#### Lemma 3

Both rules satisfy $`\mathbb{E}[\mathrm{SW}(x_m)]\ge n/m`$ against every adaptive adversary.

**Proof.**

Let $`\mathcal F_t`$ describe everything up to the arrival of $`c_t`$, before the coin of round $`t`$. Utilities are fixed on arrival, so $`\mathcal F_t`$ determines $`\mathrm{SW}(c_t)`$ and $`\mathrm{SW}(x_{t-1})`$, and the coin is independent of $`\mathcal F_t`$. We claim

<a name="equation-1"></a>

```math
\mathbb{E}[t\,\mathrm{SW}(x_t)\mid\mathcal F_t]\ \ge\ (t-1)\,\mathrm{SW}(x_{t-1})+\mathrm{SW}(c_t).\tag{1}
```

If the coin is used, equality holds. If all voters prefer $`c_t`$, then $`x_t=c_t`$ and $`\mathrm{SW}(c_t)\ge\mathrm{SW}(x_{t-1})`$, so [(1)](#equation-1) holds. If all prefer $`x_{t-1}`$, exchange the two alternatives. Taking expectations and summing over $`t=2,\dots,m`$, starting from $`\mathrm{SW}(x_1)=\mathrm{SW}(c_1)`$, gives $`m\,\mathbb{E}[\mathrm{SW}(x_m)]\ge\mathbb{E}\bigl[\sum_t\mathrm{SW}(c_t)\bigr]=n`$.

□

**First bound in Theorem [2](#thm-main)(a).**

Since $`\max_c\mathrm{SW}(c)\le n`$, both rules have distortion at most $`m`$. For the sharper bound consider the Pareto-reservoir rule. Let $`A`$ be the event $`\max_c\mathrm{SW}(c)\gt n-\frac12`$ and $`p=\mathbb{P}(A)`$. On $`A`$ let $`c_s`$ be the maximizer. The other $`n-1`$ voters contribute at most $`n-1`$ to $`\mathrm{SW}(c_s)`$, so $`u_v(c_s)\gt \frac12`$ for every $`v`$, and then every other alternative is worth less than $`\frac12`$ to $`v`$. Hence all voters rank $`c_s`$ first from its arrival on. The rule holds $`c_s`$ after round $`s`$ and never leaves it, so $`x_m=c_s`$ on $`A`$. With Lemma [3](#lem-res),

```math
\mathbb{E}[\mathrm{SW}(x_m)]\ge\max\{(n-\tfrac12)p,\ \tfrac nm\},\qquad \mathbb{E}[\max_c\mathrm{SW}(c)]\le np+(n-\tfrac12)(1-p)=n-\tfrac12+\tfrac p2 .
```

The quotient of the two bounds increases in $`p`$ up to $`p^\ast=\frac{n}{m(n-1/2)}\le1`$. Beyond $`p^\ast`$ it equals $`\frac1p+\frac1{2n-1}`$, which decreases. At $`p^\ast`$ its value is $`\frac{m(n-1/2)}{n}+\frac{1}{2n-1}=m\bigl(1-\frac1{2n}\bigr)+\frac1{2n-1}`$.

□

<a name="section-3-2"></a>

### 3.2  An improvement uniform in the electorate size

The previous improvement over $`m`$ shrinks with the number of voters. We use the fraction of voters who rank the newcomer first. A candidate with high welfare must be a record for many voters and, by unit sums, limits how much support subsequent records can receive.

**Second bound in Theorem [2](#thm-main)(a).**

Set $`\gamma=0.6915`$, $`r=3/2-\gamma=0.8085`$, $`z=\gamma^{1/m}`$ and $`\delta=(1-z)/(1-\gamma)`$. The two support thresholds are $`s_-=2\gamma-1=0.383`$ and $`s_+=2-2\gamma=0.617`$. In particular $`s_-+s_+=1`$ and $`s_+=2r-1`$. Define

```math
q_j=\frac{1-z}{1-z^j},\qquad p_j=z^{j-1}q_j.
```

The geometric sum shows $`p_j\le1/j\le q_j`$. Let $`s_j`$ be the fraction of voters for whom $`c_j`$ is a record. With independent coins, switch with probability

```math
\begin{cases} q_j & s_j\gt s_+,\\ 1/j & s_-\lt s_j\le s_+,\\ p_j & s_j\le s_- . \end{cases}
```

At $`j=1`$ all three probabilities equal $`1`$. Write $`W_j=\mathrm{SW}(c_j)/n`$ and condition on the history $`\mathcal F_j`$ through the commitment of $`c_j`$, before its coin. We bound $`\mathbb{P}(x_m=c_j\mid\mathcal F_j)`$ by multiplying a lower bound on acceptance and lower bounds on subsequent retention. Each retention bound holds at *every* continuation that still holds $`c_j`$, so the multiplication follows by iterated conditioning.

First, $`1-q_\ell=z(1-z^{\ell-1})/(1-z^\ell)`$ and $`1-p_\ell=(1-z^{\ell-1})/(1-z^\ell)`$. Thus every candidate has conditional probability at least

```math
p_j\prod_{\ell\gt j}(1-q_\ell)=z^{m-1}\delta\ge\gamma\delta .
```

If $`W_j\gt \gamma`$, a fraction greater than $`s_-`$ of voters give $`c_j`$ utility above $`1/2`$, since the mean is at most $`1/2`$ plus half that fraction. They all rank it first forever. Consequently $`s_j\gt s_-`$ and every later $`s_\ell\lt s_+`$. This gives probability at least $`(1/j)\prod_{\ell\gt j}(1-1/\ell)=1/m`$. If $`W_j\gt r`$, the permanent fraction exceeds $`s_+`$. Now $`s_\ell\lt s_-`$ for all $`\ell\gt j`$ and the guarantee improves to $`q_j\prod_{\ell\gt j}(1-p_\ell)=\delta`$.

Let $`f(w)`$ be the largest applicable bound. Commitment gives

```math
\mathbb{E}[\mathrm{ALG}/n]=\sum_j\mathbb{E}[W_j\mathbb{P}(x_m=c_j\mid\mathcal F_j)] \ \ge\ \mathbb{E}\left[\sum_j W_j f(W_j)\right].
```

Pathwise $`\sum_j W_j=1`$. For $`Q=\max_j W_j\le\gamma`$, the sum on the right is at least $`\gamma\delta\ge Q\delta`$. For $`Q\gt r`$ the maximizing term alone suffices. In the remaining range it is at least $`Q/m+\gamma\delta(1-Q)\ge Q\delta`$, since

```math
m\delta(1+\gamma-\gamma/Q) \le\frac{\ln(1/\gamma)}{1-\gamma}(1+\gamma-\gamma/r)\lt 1.
```

The first inequality uses $`1-\exp(-x)\le x`$ and $`Q\le r`$. For the strict inequality take $`t=0.36892`$. Direct rational arithmetic gives

```math
\gamma\sum_{i=0}^6\frac{t^i}{i!}\gt 1,\qquad t(1+\gamma-\gamma/r)\lt 1-\gamma.
```

The first comparison gives $`\ln(1/\gamma)\lt t`$, and the second provides the required margin. We do not claim these parameters are optimal. Taking expectations proves distortion at most $`1/\delta`$. Finally $`m(1-\gamma^{1/m})`$ increases to $`\ln(1/\gamma)`$, by differentiation and $`\exp(x)\gt 1+x`$ for $`x\gt 0`$. Evaluating at $`m=2`$ gives the stated uniform bound.

□

<a name="sec-attack"></a>

### 3.3  The attack

Partition the voters into $`G_0`$ and $`G_1`$ with $`|G_0|=a=\lfloor n/2\rfloor`$ and $`|G_1|=b=\lceil n/2\rceil`$. An arrival on side $`s`$ is ranked first, among all arrivals so far, by every voter in $`G_s`$, and last by every voter in $`G_{1-s}`$. The first arrival has the assigned side $`0`$ even though the initial ranking is trivial. The whole profile after round $`t`$ is therefore a function of the sides $`s_1,\dots,s_t`$. Write $`s(x)`$ for the side on which alternative $`x`$ arrived.

#### Reference process $`Q`$.

This is a process on rankings only, with no utilities attached. Set $`s_1=0`$ and $`s_t=1-s(x_{t-1})`$ for $`t\ge2`$. Let

<a name="equation-2"></a>

```math
w_t=\mathbb{P}_Q(x_m=c_t),\qquad\text{so that}\quad \sum_{t=1}^m w_t=1 .\tag{2}
```

#### Attack $`A_\tau`$

(for $`1\le\tau\le m-1`$, with $`\tau`$ fixed before round 1). In rounds $`t\le\tau`$ use the sides of $`Q`$. The side $`g=s_\tau`$ is known when $`c_\tau`$ is created. In all rounds $`t\gt \tau`$ use side $`1-g`$, whatever the rule does. Figure [1](#fig-attack) shows an example.

<a name="fig-attack"></a>

![The incumbent changes from candidate 1 to 3 to 4, then stays at 4.](attack.svg)

**Figure 1.** The attack $`A_4`$ with $`m=7`$ on one path. After round $`1`$ each newcomer tops the side opposite to the incumbent on this path. White alternatives are worth almost nothing, the black one is worth almost $`1`$ to each voter in $`G_0`$, and the grey ones share the value of $`G_1`$. While the rule holds $`c_4`$, the sides coincide with those of the reference process.

#### Utilities.

Fix $`0\lt e\lt \frac1{5m^2}`$. For a voter $`v`$ let $`B_v`$ be the sum of her utilities for $`c_1,\dots,c_{\tau-1}`$. The utility of $`c_t`$ for $`v`$ is as follows.

| Round | $`v\in G_{s_t}`$ | $`v\notin G_{s_t}`$ |
| --- | --- | --- |
| $`t\lt \tau`$ | $`e(m+t)`$ | $`e(m-t)`$ |
| $`t=\tau`$ | $`1-B_v-\sum_{j\gt \tau}e(m-j)`$  ($`v\in G_g`$) | $`e(m-\tau)`$  ($`v\in G_{1-g}`$) |
| $`t\gt \tau`$ | $`r_v+et`$  ($`v\in G_{1-g}`$) | $`e(m-t)`$  ($`v\in G_g`$) |



Here $`r_v=\frac{1}{m-\tau}\bigl(1-B_v-e(m-\tau)-e\sum_{j\gt \tau}j\bigr)`$.

<a name="lem-legal"></a>

#### Lemma 4

$`A_\tau`$ is a legal adaptive adversary. In every history the utilities are fixed on arrival, nonnegative, free of ties, sum to $`1`$ for each voter, and induce the prescribed rankings.

**Proof.**

*Commitment.* For $`t\lt \tau`$ the utilities depend on $`t`$ and $`s_t`$ only. At round $`\tau`$ both $`g`$ and $`B_v`$ are known, and all later sides are already determined, so $`r_v`$ and the sums over $`j\gt \tau`$ are known as well.

*Sums.* For $`v\in G_g`$, $`c_\tau`$ receives the complement of all her other utilities. For $`v\in G_{1-g}`$, $`B_v+e(m-\tau)+\sum_{t\gt \tau}(r_v+et)=1`$ by the choice of $`r_v`$. This uses $`\tau\le m-1`$.

*Order.* The small utilities $`e(m\pm t)`$ lie in $`[0,2me]`$, and those of one voter total less than $`2m^2e`$. For $`v\in G_g`$ the utility of $`c_\tau`$ is at least $`1-2m^2e\gt 2me`$. For $`v\in G_{1-g}`$ we have $`r_v\ge(1-3m^2e)/m\gt 2me`$, so each $`c_t`$ with $`t\gt \tau`$ exceeds everything that arrived up to round $`\tau`$, and these utilities increase with $`t`$. Among small utilities, $`e(m+t)`$ exceeds all earlier ones, and $`e(m-t)`$ is below all earlier ones because $`m-t\lt m-j\lt m+j`$ for $`j\lt t`$. Hence there are no ties and “first” and “last” are as prescribed.

□

<a name="lem-coupling"></a>

#### Lemma 5 (Coupling)

For every rule and every $`\tau\le m-1`$, $`\ \mathbb{P}_{A_\tau}(x_m=c_\tau)=w_\tau`$.

**Proof.**

Fix the seed $`\omega`$ and run the rule with it in both processes. We show that $`x_m=c_\tau`$ holds in $`A_\tau`$ if and only if it holds in $`Q`$. The rule's decision in round $`t`$ is determined by $`\omega`$, $`t`$, $`n`$, $`m`$, the profile after round $`t`$, and its past decisions.

Rounds $`t\le\tau`$. Both processes start with side $`0`$. If they agree up to round $`t-1`$, they have the same $`x_{t-1}`$ and compute $`s_t`$ by the same formula, so the rule has the same information and makes the same decision. Hence the processes agree through round $`\tau`$.

Rounds $`t\gt \tau`$. Suppose that in one of the processes the rule holds $`c_\tau`$ in all rounds $`\tau,\dots,m`$. Then $`x_\tau=c_\tau`$ in both. Let $`t\gt \tau`$ and suppose that the processes agree up to round $`t-1`$. Then $`x_{t-1}=c_\tau`$ in both. Process $`Q`$ uses side $`1-s(x_{t-1})=1-g`$, and $`A_\tau`$ uses side $`1-g`$ by definition. So the information in round $`t`$ is the same, and the rule keeps $`c_\tau`$ in both. By induction the rule holds $`c_\tau`$ throughout in both.

Rejected alternatives never return, so $`x_m=c_\tau`$ holds exactly when the rule holds $`c_\tau`$ in all rounds $`\tau,\dots,m`$. The two events therefore coincide for every $`\omega`$.

□

Once the rule has rejected or left $`c_\tau`$, the two processes may show different rankings and the rule may detect the attack. This does not matter, because the event in the lemma has then failed in both.

<a name="section-3-4"></a>

### 3.4  Proof of the lower bounds

In $`A_\tau`$ we always have $`\max_c\mathrm{SW}(c)\ge\mathrm{SW}(c_\tau)\ge a(1-2m^2e)`$. If $`x_m=c_\tau`$, then $`\mathrm{SW}(x_m)\le b+nme`$. Otherwise $`x_m`$ is either an alternative from before round $`\tau`$, with welfare at most $`2nme`$, or one from after round $`\tau`$, with welfare at most $`\frac{b}{m-\tau}+nme`$, since $`r_v\le\frac1{m-\tau}`$. By Lemma [5](#lem-coupling),

<a name="equation-3"></a>

```math
\mathbb{E}_{A_\tau}[\mathrm{SW}(x_m)]\ \le\ b\Bigl(w_\tau+\frac{1-w_\tau}{m-\tau}\Bigr)+2nme .\tag{3}
```

**Proof of Theorem [2](#thm-main)(b).**

By [(2)](#equation-2), some $`\tau\le M`$ has $`w_\tau\le\frac1M`$. For this $`\tau`$ the bracket in [(3)](#equation-3) is at most $`\frac1M+\frac1{m-M}=\frac{m}{M(m-M)}`$. Letting $`e\to0`$ gives the first claim. For $`M=\lfloor m/2\rfloor`$ we have $`M(m-M)=\lfloor m^2/4\rfloor \ge\frac{m^2-1}4`$. For odd $`n`$, $`\frac ab=\frac{n-1}{n+1}\ge\frac12`$.

□

<a name="section-3-5"></a>

### 3.5  The exact limit for the two-bloc construction

<a name="prop-family"></a>

#### Proposition 6

Write $`[x]_+=\max\{x,0\}`$. For $`m\ge3`$, let $`L_m`$ be the unique solution in $`(0,1]`$ of

```math
F_m(L)=\sum_{t=1}^{m-2}\left[\frac{L-1/(m-t)}{1-1/(m-t)}\right]_+=1 .
```

Every rule has distortion at least $`(a/b)/L_m`$ under full feedback. For even $`n`$, the optimal worst-case ratio within the family $`\{A_\tau\}`$ tends to $`1/L_m`$ as $`e\downarrow0`$ with $`m`$ fixed. Moreover $`1/(mL_m)\to\kappa`$, proving Theorem [2](#thm-main)(c).

**Proof.**

The function is continuous, strictly increasing wherever positive, and takes values $`0`$ and $`m-2`$ at the endpoints. Write $`L=L_m`$ and $`v_t`$ for its summands, setting $`v_{m-1}=v_m=0`$. In particular $`v_1\gt 0`$. If every bracket in [(3)](#equation-3) exceeded $`L`$, then $`w_t\gt v_t`$ for every positive summand, contradicting $`\sum_t w_t=1`$. This proves the lower bound in the limit $`e\downarrow0`$, uniformly in the rule.

For the reverse inequality within this family, switch in round $`t\ge3`$ if every voter whose previous favourite was the incumbent now ranks the newcomer first. Otherwise, including round $`2`$, switch with probability $`v_t/\sum_{j\le t}v_j`$. In $`Q`$, after round $`2`$ the incumbent is always the favourite of precisely the bloc on its side. Indeed, the other side receives the new record and the incumbent's own side keeps its previous favourite. Thus the forced switch never fires in $`Q`$. Telescoping the remaining retention probabilities gives $`w_t=v_t`$.

In $`A_\tau`$, the coupling gives the same probability of finishing with $`c_\tau`$. If the rule rejects $`c_\tau`$, necessarily $`\tau\ge2`$. The incumbent is then the favourite of exactly $`G_{1-g}`$ and $`c_{\tau+1}`$ forces a switch. If the rule takes $`c_\tau`$ but subsequently leaves it, the final choice also arrives after $`\tau`$. For even $`n`$, $`\mathrm{OPT}/(n/2)\to1`$ and $`\mathbb{E}[\mathrm{ALG}]/(n/2)\to v_\tau+(1-v_\tau)/(m-\tau)\ge L`$, including $`\tau=m-1`$. These limits are uniform over the finitely many targets.

For fixed $`u\gt 1`$, $`F_m(u/m)`$ is a Riemann sum with positive summands supported on $`t/m\lt 1-1/u`$. On that interval the denominators converge uniformly to $`1`$. Hence

```math
F_m(u/m)\longrightarrow\int_0^{1-1/u}\left(u-\frac1{1-s}\right)ds=u-1-\ln u .
```

The limit is strictly increasing for $`u\gt 1`$ and equals $`1`$ at the stated $`y`$. Taking $`u`$ on either side of $`y`$ and using monotonicity gives $`mL_m\to y`$. The lower bound is uniform in $`n`$ because $`L_m`$ depends only on $`m`$.

□

<a name="tab-num"></a>

| $`m`$ | 4 | 6 | 8 | 10 |
| --- | --- | --- | --- | --- |
| Lower bound $`\lfloor m^2/4\rfloor /m`$ | 1.00 | 1.50 | 2.00 | 2.50 |
| Best lower bound from this family, $`1/L_m`$ | 1.40 | 1.97 | 2.63 | 3.25 |
| Upper bound $`\frac34m+\frac13`$ (Pareto-reservoir) | 3.33 | 4.83 | 6.33 | 7.83 |

**Table 2.** Bounds on optimal welfare distortion for $`n=2`$ under full feedback, rounded to two decimals.

<a name="sec-limited"></a>

## 4  Welfare with limited feedback

<a name="sec-fixed"></a>

### 4.1  A fixed number of hidden observations

<a name="thm-one"></a>

#### Theorem 7

For $`n\ge2`$ and $`1\le k\lt m`$, set $`\alpha=2^{-(k+1)}`$ and let $`\xi`$ be the positive root of

<a name="equation-4"></a>

```math
\alpha \xi^2+\bigl(n-(n-1)\alpha\bigr)\xi=nm(n-1).\tag{4}
```

With $`b=\lceil n/2\rceil`$, the optimal welfare distortion satisfies

```math
\sqrt{bm/n}-O(\log m)\ \le\ U_k(n,m)\ \le\ \min\{m,1+\xi\} \le\ \min\{m,1+\sqrt{2^{k+1}n(n-1)m}\}.
```

The lower estimate is asymptotic as $`m\to\infty`$, with an absolute error constant. In particular $`U_k(n,m)=\Theta_{n,k}(\sqrt m)`$ for fixed $`n\ge2`$ and fixed $`k\ge1`$. For two voters and two hidden looks,

<a name="equation-5"></a>

```math
\sqrt{m/2}-O(\log m)\ \le\ U_2(2,m)\ \le\ \frac{\sqrt{225+64m}-13}{2}.\tag{5}
```

**Lower bound in Theorem [7](#thm-one).**

One look suffices. Fix a rule with finite guarantee $`D`$ and consider the fixed ranking stream with $`c_1`$ on side $`0`$ and every later arrival on side $`1`$ as defined in Section [3.3](#sec-attack). On this stream set

```math
s_j=\mathbb{P}(x_j=c_1),\qquad p_t=\mathbb{P}(x_{t-1}=c_1,\ x_t=c_t)=s_{t-1}-s_t .
```

The equality uses irreversibility. The oblivious attack $`A_1`$ has exactly these rankings, a target of welfare tending to $`a=\lfloor n/2\rfloor`$ and all other candidates of welfare tending to $`b/(m-1)`$. Letting $`e\downarrow0`$ gives

<a name="equation-6"></a>

```math
\frac1D\le s_m+\frac{b}{a(m-1)} .\tag{6}
```

For *each* fixed $`t\in\{2,\ldots,m-1\}`$ consider a separate adversary. Use the small utilities from Section [3.3](#sec-attack) for the fixed sides before $`t`$, and look once just after $`t-1`$.

- If the incumbent is $`c_1`$, put the high-value candidate on side $`1`$ at $`t`$ and use side $`0`$ thereafter, with the target and suffix utilities of Section [3.3](#sec-attack). Through the decision at $`t`$ the rankings agree with the fixed stream. The unconditional probability of this branch and acceptance of its target together is $`p_t`$.

- Otherwise give every voter new records from $`t`$ onward. With $`B_v`$ her utility spent before $`t`$, set

```math
u_v(c_j)=\frac{1-B_v}{m-t+1}+e\left(j-\frac{m+t}{2}\right), \qquad t\le j\le m .
```

The perturbations sum to zero and the smallest new value exceeds $`2me`$ for $`0\lt e\lt 1/(5m^2)`$. Both continuations therefore respect commitment, unit sums and strict rankings.

The first branch has probability $`s_{t-1}`$ and its optimum is at least $`b(1-2m^2e)`$. On this branch an output other than the target has limiting welfare at most $`a/(m-t)`$. On the other branch the corresponding bound is $`n/(m-t+1)`$. Since $`a/(m-t)\le n/(m-t+1)`$, taking $`e\downarrow0`$ yields

```math
\frac{s_{t-1}}D\le p_t+\frac{n}{b(m-t+1)},\qquad s_t\le (1-1/D)s_{t-1}+\frac{n}{b(m-t+1)} .
```

All these inequalities constrain the *same* sequence $`(s_j)`$ because the rule is never told the test date. Iteration from $`s_1=1`$, using the geometric sum bounded by $`D`$, gives for $`2\le j\le m-1`$

<a name="equation-7"></a>

```math
s_j\le \exp(-(j-1)/D)+\frac{nD}{b(m-j+1)} .\tag{7}
```

If $`D\gt \sqrt m`$ the result follows immediately. Otherwise choose $`j=1+\lceil \sqrt m\ln m\rceil`$, which is at most $`m-1`$ for large $`m`$. Then $`s_m\le s_j`$, and [(6)](#equation-6)–[(7)](#equation-7) imply

```math
1\le D/m+\frac{bD}{a(m-1)}+\frac{nD^2}{b(m-j+1)} .
```

The first two terms sum to $`O(m^{-1/2})`$ uniformly since $`b/a\le2`$. Rearranging and taking square roots gives $`D\ge\sqrt{bm/n}-O(\log m)`$.

□

#### Two ways to vote.

The upper bound uses a single draw at the start to choose between two modes. A *record* below means a new first choice of at least one voter. A $`v`$-record is specifically a new first choice of voter $`v`$. The first candidate is a record for everyone.

1. In the *baseline mode*, take every record and ignore every other arrival.

2. In the *randomized mode*, choose a voter $`v`$ uniformly once. At every $`v`$-record, including $`c_1`$, take the candidate and replace a private bit by an independent fair bit. Between $`v`$-records, follow the baseline decisions if the bit is $`0`$, and keep the incumbent if the bit is $`1`$.

In both modes the incumbent is always someone's current favourite. For the baseline, a candidate that would end this property is itself a record and hence taken. In the randomized mode a $`1`$ holds the chosen voter's favourite until the next $`v`$-record, while a $`0`$ uses the baseline rule. In particular on every realized stream

<a name="equation-8"></a>

```math
\mathrm{ALG}\ge 1/m,\qquad \mathrm{OPT}-\mathrm{ALG}\le n-1 .\tag{8}
```

Indeed, one voter weakly prefers the final incumbent to the optimum and each other voter's possible gain is at most $`1`$.

<a name="lem-match"></a>

#### Lemma 8 (Matching the observed choices)

Fix the adversary's seed and let $`V_v`$ be the highest utility of voter $`v`$ on the deterministic baseline stream. Conditional on using the randomized mode and choosing $`v`$, the rule ends with utility at least $`V_v`$ for that voter with probability at least $`2^{-(k+1)}`$.

**Proof.**

The look dates partition the baseline stream into at most $`k+1`$ intervals. Each interval ends at a look or at the horizon. Fix $`v`$ and mark the interval containing her final favourite on this stream. The marked interval may depend on $`v`$. This is only an argument about the rule's distribution.

*Before the marked interval.* Require that each earlier interval end with the baseline incumbent and bit $`0`$. At the start regard the bit as $`0`$. Given success so far, the observed decisions agree with the baseline. Because there is no intervening feedback, both the date of the next look and the whole interval of offers agree with the baseline. If no $`v`$-record occurs, both requirements persist. Otherwise the last $`v`$-record resets the two incumbents to the same candidate. A $`0`$ on that record suffices for agreement through the end of the interval. Its date is fixed before any coins in the interval are drawn. The conditional probability of meeting both requirements is at least $`1/2`$.

*In the marked interval.* This interval also agrees with the baseline up to and including its last offer. A $`1`$ on its last $`v`$-record suffices to finish the interval holding the voter's favourite with utility $`V_v`$. The relevant bit is fair regardless of how many earlier records occurred. No agreement about future observed winners is required.

*After the marked interval.* The adversary may now choose a different continuation, including different future look dates. Condition separately on each successful entry history. Until the next look or the horizon, the new interval is fixed. If it has no $`v`$-record, the bit stays at $`1`$ and the incumbent is retained. Otherwise a $`1`$ on the last $`v`$-record suffices to finish with the bit set and with utility at least $`V_v`$. The earlier value was committed and every $`v`$-record strictly improves it. Thus the conditional probability of success is again at least $`1/2`$.

For clarity, write $`h`$ for the number of looks strictly before the marked interval. Reaching its end successfully has probability at least $`2^{-(h+1)}`$. If it ends at the horizon, we are done. Otherwise its ending look leaves at most $`k-h-1`$ further looks. The preceding conditional estimate gives success probability at least $`2^{-(k-h)}`$ for this remainder by induction on the remaining budget, starting with one uninterrupted interval when no looks remain. Multiplication gives $`2^{-(k+1)}`$, without conditioning on the eventual sequence of observations.

□

#### The two-look case.

Suppose there are two looks on the baseline and the favourite of $`v`$ appears after the first and by the second. We can require $`0`$ at the last $`v`$-record of the first interval, then $`1`$ at the last $`v`$-record of the middle interval, then $`1`$ at the last $`v`$-record of the actual suffix. An interval with no new $`v`$-record simply preserves the required state. If the favourite appears in the first or third interval, the analogous sufficient patterns are $`111`$ and $`001`$. There are at most three required outcomes, so the success probability is at least $`1/8`$.

**Upper bound in Theorem [7](#thm-one).**

With $`\xi`$ and $`\alpha`$ from [(4)](#equation-4), choose the randomized mode with probability

```math
\eta=\frac{n}{n+\alpha \xi}, \qquad 1-\eta=\frac{\eta\alpha \xi}{n}.
```

Fix the adversary's seed. Let $`O`$ denote the optimum on the baseline stream and $`W_{\rm rand}`$ the expected welfare in randomized mode. On that mode's successful event for $`v`$, welfare is at least $`V_v\ge1/m`$, and even on failure [(8)](#equation-8) holds. Averaging Lemma [8](#lem-match) over the chosen voter yields

```math
W_{\rm rand}\ge\frac{1-\alpha}{m}+\frac{\alpha}{n}\sum_v V_v \ge\frac{1-\alpha}{m}+\frac{\alpha O}{n}.
```

The optimum may differ on the two modes. To account for this, bound the excess of optimum over achieved welfare on the randomized paths using [(8)](#equation-8). Then

```math
\begin{aligned} \mathbb{E}[\mathrm{OPT}-(1+\xi)\mathrm{ALG}] &\le (1-\eta)\left(O-\frac{1+\xi}{m}\right) +\eta\left(n-1-\xi W_{\rm rand}\right)\\ &\le \eta\left(n-1- \frac{\alpha \xi^2+(n-(n-1)\alpha)\xi}{nm}\right)=0 . \end{aligned}
```

The coefficient of $`O`$ cancels by the choice of $`\eta`$, and the last equality uses [(4)](#equation-4). The argument holds for every adversary seed. Dropping the positive linear term in [(4)](#equation-4) gives the simpler upper estimate. The reservoir rule supplies the cap $`m`$. For $`n=k=2`$, $`\alpha=1/8`$ and $`\xi^2+15\xi=16m`$, giving [(5)](#equation-5).

□

#### Sharpness of the probability in Lemma [8](#lem-match).

Fix a voter $`v`$ in advance and take $`m=2(k+1)`$. At odd dates offer a record for $`v`$ alone, and at even dates for every other voter. Treat $`c_1`$ as the initial record for all. Look after each even date up to $`2k`$. On the baseline, every look returns the latest candidate. Until date $`2k`$ use the small values $`e(m+t)`$ for the favoured side and $`e(m-t)`$ for the other, as in Section [3.3](#sec-attack). If all looks agree with the baseline, put nearly all of $`v`$'s utility on $`c_{2k+1}`$ and the other voters' on $`c_{2k+2}`$, using the target and suffix formulas there. Thus $`V_v\to1`$ as $`e\downarrow0`$.

At the first different observation, instead complete each voter's remaining sum by nearly equal increasing records as in the lower bound of Theorem [7](#thm-one). There are at least two slots left, so for small $`e`$ every utility of $`v`$ on a deviating path is below $`V_v`$. The test uses only the returned label. Conditional on having chosen $`v`$, agreement at all $`k`$ looks requires $`k`$ successive zero bits, and retaining $`c_{2k+1}`$ then requires a one. The probability is exactly $`2^{-(k+1)}`$. This example concerns the conditional capture probability for this rule. It leaves the optimal dependence of distortion on $`k`$ open.

<a name="sec-growing"></a>

### 4.2  When the number of observations grows

For a fixed electorate, the first change of scale occurs as soon as the look budget tends to infinity. A fixed increase in the exponent of $`m`$ requires logarithmically many looks. The distinction follows from the next result. Let

```math
B_k(m)=\sqrt{m\min\{2^k,m^{1/3}\}},\qquad C_k(m)=\min\{k\sqrt m,m^{2/3}k^{1/3}\}.
```

<a name="thm-many"></a>

#### Theorem 9 (Growing budgets)

For $`n\ge2`$ and $`1\le k\lt m`$,

```math
\Omega\bigl(\max\{B_k(m),C_k(m)\}\bigr)\ \le\ U_k(n,m)\ \le\ O\bigl(\min\{m,n2^{k/2}\sqrt m,nm^{2/3}k^{1/3}\}\bigr).
```

The $`B_k(m)`$ bound holds even for hidden dates chosen in advance. The $`C_k(m)`$ argument allows adaptive dates. In particular, for every fixed $`n\ge2`$,

<a name="equation-9"></a>

```math
U_k(n,m)=\Theta_n(2^{k/2}\sqrt m) \qquad (1\le k\le \tfrac13\log_2 m).\tag{9}
```

For the same fixed electorate we also have

```math
U_k(n,m)=\Theta_n(m^{2/3}k^{1/3}) \qquad (m^{1/4}\le k\lt m).
```

The constants in both ranges are independent of $`k`$ and $`m`$.

#### Idea of the lower bound.

Build a common ranking stream in stages. Each stage offers one record for bloc $`A`$, then a run of records for bloc $`B`$. The rule cannot often hold an $`A`$ candidate at the end of a long run, since a well-timed $`B`$ offer could carry almost all the value. A final long run therefore leaves little probability available for $`A`$. We use a binary search tree to divide this probability among many mutually exclusive targets. A path in the tree specifies the tests for one target. The proposer knows the target in advance, so it can sort the tests by date.

**First lower bound in Theorem [9](#thm-many).**

Take $`m`$ sufficiently large. Put

```math
d=\min\{k-1,\lfloor (\log_2 m)/3\rfloor \},\qquad N=2^d.
```

Then $`\tfrac12\min\{2^k,m^{1/3}\}\le N\le m^{1/3}`$. Suppose a rule has guarantee $`D\le\sqrt{mN}/100`$. Use the blocs $`A=G_0`$ and $`B=G_1`$ of sizes $`a,b`$ from Section [3.3](#sec-attack). Write $`A_j`$ for the first candidate in stage $`j`$. The ordinal reference stream consists of $`N`$ stages of the form

```math
A_j,\ \underbrace{B,\ldots,B}_{L_j\ {\rm arrivals}},
```

where every letter gives the side of the arrival. Each $`B`$ denotes a new candidate. Complete unused dates arbitrarily with strict rankings. Let $`Y_j`$ be the indicator that the incumbent at the end of stage $`j`$ arrived on side $`A`$ in *any* stage. These indicators are defined jointly by running the rule on this one fixed stream.

*The test dates.* Recursively split the integer interval $`[1,N]`$ into equal halves, starting at depth $`0`$. For a split let $`j`$ be the largest index in its left half. Each $`j\lt N`$ occurs once. Write $`\ell(j)`$ for that split's depth. Set

```math
L_j=\lceil (d-\ell(j)+3)D\rceil \quad(j\lt N),\qquad L_N=\lfloor m/4\rfloor .
```

There are $`2^\ell`$ splits at depth $`\ell`$. Since $`\sum_{i\ge1}(i+3)2^{-i}=5`$, the stages occupy at most $`2N+5ND+m/4\le m/2`$ dates for all sufficiently large $`m`$. Here $`ND\le m/100`$. This leaves at least half the horizon for completing utilities. The definition covers $`N=1`$, when there are no splits.

*A bound at the end of each run.* Consider any $`B`$ arrival at date $`t`$ in a stage. Write $`s`$ for the probability of holding an $`A`$ candidate just before it and $`s'`$ for the corresponding probability just after it, on the reference stream. The probability of leaving side $`A`$ at this date is $`s-s'`$. Follow the reference with small utilities $`e(m\pm t)`$ up to this test, and look just before the offer. If the incumbent is on side $`A`$, give the new $`B`$ candidate value tending to $`1`$ for its bloc and pay the $`A`$ bloc over the suffix as in Section [3.3](#sec-attack). Otherwise use the nearly uniform completion of Theorem [7](#thm-one). On the first event, acceptance of the valuable candidate agrees with departure from $`A`$ in the reference. Every other output has limiting welfare at most $`2n/m`$. Thus

```math
bs\le D\bigl(b(s-s')+2n/m\bigr),\qquad s'\le(1-1/D)s+4/m .
```

The test is a separate one-look adversary for each date, so these inequalities constrain the same stream. Iterating within each run from an initial probability at most one gives

<a name="equation-10"></a>

```math
\mathbb{P}(Y_j=1)\le \exp(-L_j/D)+4D/m .\tag{10}
```

In particular $`\mathbb{P}(Y_N=1)\le5D/m`$ for sufficiently large $`m`$, since $`D\le m^{2/3}/100`$.

*A different set of tests for each target.* Fix $`h\in[1,N]`$. For each split on the path to leaf $`h`$ check its stage $`j`$. Require $`Y_j=0`$ if $`j\lt h`$ and $`Y_j=1`$ if $`j\ge h`$. Also require $`Y_N=1`$. Denote the joint event on the reference stream by $`E_h`$. This uses $`d+1\le k`$ looks. The tests can be made in increasing order of $`j`$ because the leaf determines the entire list. Two distinct leaves require opposite bits at the split where their paths diverge. Hence

<a name="equation-11"></a>

```math
\sum_{h=1}^N\mathbb{P}(E_h)\le\mathbb{P}(Y_N=1)\le 5D/m .\tag{11}
```

For example, with $`N=4`$ and $`h=3`$, the chronological tests require $`Y_2=0`$, $`Y_3=1`$ and $`Y_4=1`$. Leaf $`4`$ instead requires $`Y_3=0`$, while leaves $`1,2`$ require $`Y_2=1`$.

*Putting value on the target.* Follow the reference stream and make the prescribed looks. On the first failed test stop the stages and use a nearly uniform completion from the next date. Otherwise continue until stage $`N`$ and then complete. Use small utilities as above, with this single change at and after stage $`h`$. For voters in $`A`$ give every $`A_j`$ with $`j\ge h`$ that is offered during the stages utility

```math
u+et,\qquad u=1/(2N),
```

where $`t`$ is the arrival date. This choice is made before the rule acts. It preserves the reference rankings during the stages since all subsequent $`A`$ records strictly improve. At most $`N`$ candidates receive the larger values. Each voter therefore has at least $`1/2-O(m^2e)`$ left at completion. Spread that residual evenly over the remaining dates with the centred increasing perturbation in Theorem [7](#thm-one). For small enough $`e`$ these values lie above the earlier tiny values and below any larger $`A`$ values, since $`2/m\lt u`$ for large $`m`$. This ensures strict rankings, nonnegativity and unit sums on every branch. Agreement with reference rankings is needed only until completion begins.

The probability of failure before stage $`h`$ is at most

```math
\sum_{i=1}^{d}\exp(-(i+3))+4dD/m \lt  1/2
```

by [(10)](#equation-10), because there is at most one earlier test at each depth. Hence $`\mathbb{E}[\mathrm{OPT}]\ge au/2`$. Ending with one of the larger $`A`$ candidates requires $`E_h`$. Indeed a failed earlier test prevents all large offers, and a failed later test leaves a $`B`$ incumbent with no further large offer to come. Coupling with the reference until the first failure proves this inclusion for every private seed. Any other output has limiting welfare at most $`2n/m`$. Letting $`e\downarrow0`$ gives

```math
au/2\le D\left(au\mathbb{P}(E_h)+2n/m\right).
```

By [(11)](#equation-11) some leaf has $`\mathbb{P}(E_h)\le5D/(mN)`$. Since $`n/a\le3`$, it follows that

```math
\frac12\le\frac{5D^2}{mN}+\frac{12DN}{m} \le\frac{5}{10000}+\frac{12}{100},
```

a contradiction. This proves the lower bound with an absolute constant.

□

**A complementary lower bound for adaptive dates.**

We show

<a name="equation-12"></a>

```math
U_k(n,m)=\Omega\left(\min\{k\sqrt m,m^{2/3}k^{1/3}\}\right).\tag{12}
```

For $`k\lt 8`$ use Theorem [7](#thm-one). For $`8\le k\lt m`$ let

```math
H=\lfloor k/8\rfloor ,\qquad r=\min\{\lfloor k/8\rfloor ,\lfloor (m/k)^{1/3}\rfloor \},\qquad L=\lfloor m/8\rfloor .
```

Here $`H=\Theta(k)`$ and $`r=\Theta(\min\{k,(m/k)^{1/3}\})`$. We again use $`A`$ and $`B`$ as sides, with sizes $`a,b`$. In this proof the reference process itself uses some looks. An incumbent's side is known from its label and the preceding offers.

*Reference process.* Start with $`c_1`$ on side $`A`$. Run $`H`$ stages, each beginning with a known incumbent side $`S`$.

1. Phase I offers $`r`$ candidates on the side opposite to $`S`$. Look at the end. If the incumbent is still on $`S`$, end this stage immediately.

2. Otherwise run phase II, offering $`r`$ consecutive pairs $`A,B`$. Look at the end of this phase as well.

After the last stage, write $`S_*`$ for the observed side. Offer a tail of $`L`$ candidates on the opposite side. The stages and tail occupy at most $`1+3Hr+L\le1+m/2`$ arrivals since $`kr\le m`$. All adversaries below can therefore complete utilities over at least $`m/3`$ remaining dates for large $`m`$. Extra looks never affect the rule's observations. All probabilities below refer to the common reference process with its ordinary stage-end decisions.

*Few paths survive the tail.* Let $`F`$ be the event that the final stage's incumbent is still held at the end of the tail. There is a fixed offset $`j`$ in the tail at which the unconditional probability of first abandoning this incumbent is at most $`1/L`$, by disjointness. Follow the reference with small utilities and look just before this offset. If the incumbent is unchanged, put a high-value offer on the opposite side, as in Section [3.3](#sec-attack), paying the other side over the suffix. Otherwise complete with nearly uniform records. The first branch has probability at least $`\mathbb{P}(F)`$ and acceptance of its high offer has unconditional probability at most $`1/L`$. The offset is fixed even though its calendar date may depend on the phase-end observations. Consequently

<a name="equation-13"></a>

```math
a\mathbb{P}(F)\le D(b/L+3n/m),\qquad \mathbb{P}(F)\le C D/m\tag{13}
```

for an absolute constant $`C`$, using $`n/a\le3`$.

*Target dates.* Select a list of possible targets in each stage using the distribution of the reference process, before drawing the rule's seed. A target is specified by its stage, phase and offset. Call a target eligible on a path if its phase occurs and the incumbent immediately before the target is on the opposite side from the offer.

- If the probability that phase I ends on its initial side is at least $`1/2`$, select all $`r`$ dates of phase I. Each is eligible with probability at least $`1/2`$, since leaving that side during this phase is irreversible.

- Otherwise phase II is reached with probability greater than $`1/2`$. In each pair at least one of its two dates is eligible whenever that phase occurs. Indeed, if the incumbent before the $`A`$ offer is already on $`A`$, it must still be on $`A`$ before the $`B`$ offer. Choose the date of larger unconditional eligibility probability in each pair. It has probability at least $`1/4`$. Of these $`r`$ dates keep a majority side, breaking ties arbitrarily, so that at least $`r/2`$ dates of a common side remain.

Thus within each stage only one phase is used and, on each path, all its selected offers have the same side. There are at least $`Hr/2`$ targets in total.

*An attack for one target.* Simulate the reference with tiny utilities up to the target. If its phase is skipped or it is ineligible, complete uniformly. Test eligibility with a look immediately before the target. On eligibility, let $`G`$ be the offer's side. From this offer onward give voters in $`G`$ value $`u+et`$ for every offer on $`G`$ at date $`t`$, where $`u=1/(10r)`$. All other entries during the simulation remain small. Use the following additional tests.

- Check immediately after the target that it was taken.

- Just before each later selected date of the same stage, require the incumbent to be on $`G`$.

- At every phase end from the target onward, and at the end of the tail, require the incumbent to be on $`G`$.

On the first failure complete the remaining utilities uniformly, starting at the next uncommitted date. The same completion is used after the tail. Coincident looks can be shared. The total number is at most $`2H+r+2\le k`$.

There are at most $`2r`$ larger entries per voter. Within the target stage at most $`r`$ can be in phase I and $`r`$ in phase II. Each subsequent stage begins on $`G`$ and offers only the opposite side in phase I. Entering its phase II would already have failed a phase-end test, so the simulation would have stopped. The tail also offers only the opposite side on surviving paths. Thus the residual budget is at least $`4/5-O(m^2e)`$ and the same centred increasing completion used above is legal, with $`3/m\lt u`$ for sufficiently large $`m`$. If a test fails after the target is offered, the incumbent is on the opposite side and no large entry remains available. In particular, failure of the immediate adoption test leaves the opposite incumbent by eligibility.

*Disjoint successes.* Define success on the reference stream as eligibility and passage of all tests of that target. Up to failure the reference and attack have the same rankings. Within a stage, success at an earlier selected date requires holding its side just before any later selected date, making the latter ineligible. Across stages, an earlier success forces every subsequent phase I to end on its initial side. During such a phase no switch is possible on this successful path, and phase II is skipped. A later target therefore cannot succeed. Every success is contained in $`F`$ because retaining the side throughout the opposite tail requires retaining the incumbent. By [(13)](#equation-13) some target has success probability at most $`2CD/(mHr)`$.

The optimum on its eligible paths is at least $`au`$. A larger output requires success and has limiting welfare at most $`bu`$. All other outputs have limiting welfare at most $`3n/m`$. Hence

```math
\frac{au}{4}\le D\left(\frac{2CDbu}{mHr}+\frac{3n}{m}\right).
```

It follows that $`D=\Omega(\min\{\sqrt{mHr},m/r\})`$. Since $`Hr^3\le m`$, the first term is smaller or equal. Substituting the definitions gives [(12)](#equation-12).

□

#### Consequences for the transition.

Fix $`n\ge2`$ and let $`1\le k=k(m)\lt m`$. Theorem [9](#thm-many) gives

```math
\frac{U_{k(m)}(n,m)}{\sqrt m}\longrightarrow\infty \quad\Longleftrightarrow\quad k(m)\longrightarrow\infty .
```

The lower bound forces divergence whenever $`k`$ tends to infinity. If $`k`$ fails to tend to infinity, it has a bounded subsequence, on which Theorem [7](#thm-one) bounds the ratio. Similarly, the ratio stays bounded exactly when $`k=O(1)`$. For instance $`k=\lceil \log_2\log_2 m\rceil`$ gives $`\Theta_n(\sqrt{m\log m})`$.

A stronger requirement is distortion at least $`m^{1/2+\epsilon}`$ for some fixed $`\epsilon\gt 0`$ and all sufficiently large $`m`$. This holds exactly when $`k=\Omega(\log m)`$. Necessity follows from the $`O(n2^{k/2}\sqrt m)`$ upper bound. For sufficiency use the lower bound with $`2^k\ge m^c`$ for some $`c\gt 0`$, choosing $`\epsilon\lt \min\{c/2,1/6\}`$.

**Upper bounds in Theorem [9](#thm-many).**

Theorem [7](#thm-one) gives the upper bound with factor $`2^{k/2}`$ and the cap $`m`$, and together with the lower bound proves [(9)](#equation-9). The following rule gives polynomial dependence on $`k`$ with a larger exponent of $`m`$.

*A rule with a counter.* For an integer $`r\ge1`$ and $`0\lt p\le1/n`$, maintain either an unprotected incumbent or a designated voter with a counter. In the unprotected state take any newcomer that is a record for at least one voter, including the first arrival. On taking it, designate each eligible voter with probability $`p`$ in mutually exclusive outcomes, leaving the remaining probability for no designation. Use a fresh draw each time. A designation follows that voter's next $`r-1`$ records and ignores other arrivals. On the voter's $`r`$th subsequent record, end the designation and process that very arrival as unprotected, with a fresh draw. A designation always holds the chosen voter's favourite. When unprotected the incumbent is still some voter's favourite, since an arrival that could displace it for that voter would itself be a record. Thus $`\mathrm{ALG}\ge1/m`$ on every path.

*Interval estimate.* Consider an interval starting unprotected, with a fixed stream throughout the interval conditional on the entry history. At any fixed end of a round in it, the probability of being designated is at most $`nrp`$. At any specified record for voter $`v`$ in it, the probability of starting a designation of $`v`$ is at least $`p(1-nrp)`$. A surviving designation must have started at one of the last $`r`$ records of its voter within the interval. These are fixed dates. Each date-voter pair has probability at most $`p`$ of that start. A union bound gives the first claim. For the second, apply it just before the arrival and use an independent fresh draw on the unprotected event. The first round starts unprotected with certainty.

Use this rule with $`r=\lceil (m/k)^{1/3}\rceil`$ and $`p=1/(2nkr^2)`$. Conditional on the adversary's seed, partition the run at the looks. At the start of each interval its stream and length are determined by previous signals. Call an interval clean if no designation was active at any preceding look. Write $`B`$ for the event that at least one look sees an active designation, whether or not the adversary can infer this state. By applying the interval estimate at each look conditional on no earlier such event, $`\mathbb{P}(B)\le knrp`$.

Let $`H`$ be the sum of $`u_v(c_t)`$ over all pairs $`(v,t)`$ in clean intervals with $`c_t`$ a record for $`v`$ and $`u_v(c_t)\ge1/r`$. For any such interval, condition on its entry history. The eligible pairs are now fixed. For each pair the probability of a new designation of $`v`$ at $`t`$ is at least $`p(1-nrp)`$. Once started it lasts to the end of the entire horizon, because $`r`$ further improvements would violate unit sum. Consequently at most one of these starts can occur on a path, and the eventual utility of that voter is at least the charged value. Summing first over pairs with the conditional bound and then over intervals gives

```math
\mathbb{E}[\mathrm{ALG}]\ge p(1-nrp)\mathbb{E}[H].
```

On $`B^c`$, each voter's final favourite either contributes to $`H`$ or has value below $`1/r`$. Always $`\mathrm{OPT}\le H+n/r+n\mathbf{1}_B`$. Using $`\mathrm{ALG}\ge1/m`$ yields

```math
D\le\frac1{p(1-nrp)}+\frac{mn}{r}+mnknrp \le 4nkr^2+\frac{3mn}{2r}.
```

Here $`knrp=1/(2r)`$ and $`nrp\le1/2`$. Since $`(m/k)^{1/3}\le r\le2(m/k)^{1/3}`$, both terms are $`O(nm^{2/3}k^{1/3})`$. The reservoir rule gives the other upper bound.

□

<a name="section-4-3"></a>

### 4.3  Delayed feedback and public disclosure times

<a name="thm-wdelay"></a>

#### Theorem 10

Let $`R=\lceil m/(d+1)\rceil`$. Under delay $`d`$, optimal welfare distortion is at most $`\min\{m,nR\}`$. For $`1\le M\le m-1`$ and $`K=\lceil M/(d+1)\rceil`$ it is at least

```math
\frac ab\left(\frac1K+\frac1{m-M}\right)^{-1}.
```

Thus it is $`\Theta_n(R)`$ for fixed $`n\ge2`$, uniformly in $`d`$. With at most $`k`$ publicly scheduled looks there is a rule with distortion at most $`\min\{m,n(k+1)\}`$.

**Upper bounds in Theorem [10](#thm-wdelay).**

Partition time into $`R`$ blocks of length at most $`d+1`$. In block $`j`$ independently reset with probability $`1/j`$. On a reset take the first arrival of the block and follow a fresh uniform dictator within the block. Otherwise keep the old incumbent throughout. Conditional on all past history and the adversary's seed, the stream in this block is independent of the reset and dictator, since no decision from this block is visible before its end. If $`V_j`$ is the maximum welfare in the block, conditional expected welfare after a reset is at least $`V_j/n`$ by the argument of Remark [1](#rem-obl). The probability of no later reset is $`j/R`$, independent of this block. Splitting by the last reset thus gives

```math
\mathbb{E}[\mathrm{ALG}]\ge \sum_{j=1}^R\frac1j\,\frac jR\,\frac{\mathbb{E}[V_j]}n \ge\frac{\mathbb{E}[\mathrm{OPT}]}{nR}.
```

The reservoir bound still applies. A public schedule makes at most $`k+1`$ blocks with the same independence property.

□

**Lower bound in Theorem [10](#thm-wdelay).**

Call rounds $`1,1+(d+1),1+2(d+1),\dots`$ up to $`M`$ *candidate rounds*. There are $`K`$ of them. Other rounds up to $`M`$ are *fillers*, ranked last by everyone. Rounds after $`M`$ are *payment rounds*.

*Reference process.* $`s_1=0`$. A candidate in round $`t\ge2`$ takes the side opposite to that of $`x_{t-1-d}`$, the incumbent just after the previous candidate round, or side $`0`$ if that incumbent is a filler. In this auxiliary process only, payment rounds take the side opposite to $`x_M`$'s, or side $`0`$ if $`x_M`$ is a filler. The auxiliary process need not satisfy the delay constraint.

*Attack.* Let $`\tau`$ be a candidate round and $`g=s_\tau`$. Follow the reference process up to $`\tau`$. Afterwards candidates and payment rounds use side $`1-g`$, and fillers are unchanged. Only permitted observations are used.

*Utilities.* Fillers are worth $`e(m-t)`$ to everyone. Candidates $`t\lt \tau`$ are as in Section [3.3](#sec-attack). To $`v\in G_g`$, $`c_\tau`$ is worth $`1`$ minus her other utilities, and every later alternative is worth $`e(m-t)`$. To $`v\in G_{1-g}`$, $`c_\tau`$ is worth $`e(m-\tau)`$, later candidates $`e(m+t)`$, and payment alternatives $`r_v+et`$, with $`r_v`$ chosen so that her sum is $`1`$. All later sides and round types are known at round $`\tau`$, so utilities are committed. Legality follows as in Lemma [4](#lem-legal) with $`m-M`$ in place of $`m-\tau`$.

*Coupling.* Suppose $`c_\tau`$ has been held from round $`\tau`$ to $`t-1`$. If $`t`$ is a filler, both processes show the same. If $`t`$ is a later candidate, then $`t-1-d\ge\tau`$ is a candidate round, so the reference process sees $`x_{t-1-d}=c_\tau`$ and uses side $`1-g`$. If $`t\gt M`$, then $`x_M=c_\tau`$ and it again uses side $`1-g`$. The proof of Lemma [5](#lem-coupling) now applies.

Some candidate $`\tau`$ is the final choice with probability at most $`\frac1K`$ in the reference process. Every alternative other than $`c_\tau`$ has welfare at most $`\frac b{m-M}+2nme`$. Since the target has welfare at least $`a(1-2m^2e)`$ and at most $`b+2nme`$, taking $`e\downarrow0`$ gives the claimed lower bound. For $`M=\lfloor m/2\rfloor`$, $`K\ge\frac M{d+1}`$ and $`m-M\ge M`$, giving at least $`(a/b)M/(d+2)`$. Together with distortion at least $`1`$ this is $`\Omega(R)`$.

□

<a name="section-4-4"></a>

### 4.4  Two further effects of feedback

<a name="thm-rd"></a>

#### Theorem 11

Put $`h=\lceil \log_2 n\rceil`$. For $`m\ge h+3`$, at most $`h`$ hidden looks suffice to force persistent random dictatorship to welfare distortion at least $`(n-1)(m-h-2)`$. Its distortion is always at most $`mn`$, hence of order $`mn`$ for $`m\ge2(h+2)`$.

**Proof.**

We adapt the halving idea of &#91;[7](#bib-gss26), Lemma 1&#93; to learn the identity of a random dictator under a look budget. Start with $`c_1`$ and all voters as possible dictators. While at least two remain, divide the remaining voters as evenly as possible. Give one half a new record and everyone else a new last choice. A look at the decision distinguishes the two halves because the dictator always holds a favourite. After at most $`h`$ splits the dictator $`z`$ is known. In the next round $`T\le h+2`$ offer a record to everyone except $`z`$, who ranks it last. From then on offer records only to $`z`$, ranked last by everyone else.

Use $`e(m+t)`$ for records and $`e(m-t)`$ for last choices before $`T`$, treating the first choice as a record. At $`T`$ and later use the target and suffix formulas of Section [3.3](#sec-attack) with target bloc $`[n]\setminus\{z\}`$ and other bloc $`\{z\}`$. The estimates in Lemma [4](#lem-legal) apply to these earlier small values and $`m-T\ge1`$. The rule rejects $`c_T`$ and ends with $`c_m`$, of welfare at most $`1/(m-T)+nme`$, whereas $`c_T`$ has welfare at least $`(n-1)(1-2m^2e)`$. Let $`e\downarrow0`$. The upper bound follows from $`\mathrm{ALG}\ge1/m`$ and $`\mathrm{OPT}\le n`$.

□

<a name="claim-12"></a>

#### Remark 12 (Why commitment matters)

Suppose a proposer could choose the current utility *after* the decision, while announcing its rank beforehand. Against the reservoir rule, announce unanimous records up to the first rejection $`j`$, setting $`j=m`$ if none occurs. Give the earlier records value $`et`$ at date $`t`$, all later arrivals value $`e(m-t)/(2m)`$ as unanimous last choices, and $`c_j`$ the complement to one. These assignments are feasible online under the modified timing and strictly ordered for small $`e`$. Only accepting every arrival captures $`c_j`$, with probability $`1/m!`$. The distortion tends to $`m!`$ as $`e\downarrow0`$.

<a name="sec-metric"></a>

## 5  Metric distortion with pairwise ballots

Follow the partial-information incumbent–challenger model of Fujii et al. &#91;[6](#bib-fos26)&#93;. Write $`T`$ for the public horizon. The adversary fixes the voter distances initially and extends a pseudometric on voters and candidates at each arrival, preserving all earlier distances. Each voter has a strict ordering extended on arrival. Smaller distances are preferred, and distance ties may be ordered by the adversary consistently with the earlier ordering. The rule sees only which voters prefer the incumbent to the newcomer. These voters *oppose* the newcomer. The rule keeps or replaces the incumbent as before.

Write $`\mathrm{SC}(c)=\sum_v d(v,c)`$. We require, at every deterministic round $`t\le T`$,

<a name="equation-14"></a>

```math
\mathbb{E}[\mathrm{SC}(x_t)]\le D\,\mathbb{E}[\min_{j\le t}\mathrm{SC}(c_j)] .\tag{14}
```

This form also covers zero optimal cost. Let $`D_k`$ be the optimal guarantee with at most $`k`$ hidden looks, uniformly over electorate sizes and horizons. Rules may use $`n,T,k`$. For fixed horizon and delay write $`D^{\rm del}(T,d)`$, taking the worst case over electorates. The endpoint optima over all horizons are $`3`$ with no feedback and $`5`$ with full feedback &#91;[6](#bib-fos26), Proposition 3.8 and Theorems 3.10, 3.11, 3.13&#93;.

<a name="section-5-1"></a>

### 5.1  A bounded number of looks

<a name="thm-klooks"></a>

#### Theorem 13

For all integers $`k\ge0`$,

```math
5-\frac2{2k+1}\le D_k\le5.
```

In particular a single hidden look forces at least $`13/3`$.

The upper bound follows from persistent random dictatorship under full feedback &#91;[6](#bib-fos26), Theorem 3.10&#93;. Our lower bound uses the random stream and potential method of &#91;[6](#bib-fos26), Theorem 3.13&#93; and the indistinguishable metrics of &#91;[6](#bib-fos26), Theorem 3.11&#93;. We use two layers of types per look, a common order on ties within a stage, and a final stream that uses no look.

Fix $`n\ge3`$, $`\varepsilon\in(0,1)`$ and a rule with guarantee $`D\lt 5`$ at the horizon specified below. For a rule with $`D\ge5`$ there is nothing to prove. Randomizing the adversary is legitimate by linearity of [(14)](#equation-14).

<a name="lem-unan"></a>

#### Lemma 14 (Unanimity)

At any reachable history of positive probability, a finite-distortion rule follows a unanimous comparison almost surely.

**Proof.**

Replay the adversary's prior rankings with all earlier candidates at the same point, realizing their strict orders by ties. For unanimous replacement put voters and the new candidate at $`0`$ and previous candidates at $`1`$ on the line. For unanimous retention put voters and earlier candidates at $`0`$ and the newcomer at $`1`$. Use the indicated unanimous comparison on every branch. In either case [(14)](#equation-14) forces zero expected cost at that round. The replay uses only the original permitted signals. Equivalently one may fix a prior strict profile that realizes the history and replay that prefix without signals.

□

A *pad* is a candidate so far away that every voter opposes it. It leaves the incumbent unchanged but may affect the internal state of the rule.

#### Types.

Let $`\alpha\ge1`$ be a *base level*. For $`r\in\{1,2\}`$ and nonempty $`B\subseteq[n]`$, an alternative of type $`(r,B)`$ has *level* $`\alpha+2(r-1)`$ for voters in $`B`$ and $`\alpha+2r`$ for the others. There is one more type, $`(2,\emptyset)`$, with level $`\alpha+4`$ for everyone. We identify $`(1,\emptyset)`$ with $`(2,[n])`$. The *base* is the type $`(1,[n])`$, with level $`\alpha`$ for all. The *height* is $`h(r,B)=rn-|B|\in\{0,\dots,2n\}`$, and $`N=2^{n+1}-1`$ is the number of types. For $`i\in B`$, the *child* of $`(r,B)`$ at $`i`$ is $`(r,B\setminus\{i\})`$. Its height is one larger, and only voter $`i`$'s level rises. The levels of a type $`(r,B)`$ sum to $`n(\alpha+2r)-2|B|`$.

#### A common comparison rule.

Give each type a secondary value $`b_i=3`$ on $`B`$ and $`b_i=5`$ outside $`B`$, including the terminal type $`(2,\emptyset)`$. Within the stage, voter $`i`$ ranks arrivals lexicographically by increasing

```math
(\text{level for }i,\ b_i,\ -\text{arrival time}).
```

This order is consistent both with distances equal to levels and with distances equal to the secondary values. Indeed at the three levels $`\alpha,\alpha+2,\alpha+4`$ the possible secondary values are respectively $`\{3\},\{3,5\},\{5\}`$. A child at $`i`$ is opposed exactly by $`i`$. In the transition from $`(1,\{i\})`$ to $`(2,[n])`$ voter $`i`$ sees a level increase and everyone else has the same level and a better secondary value. At other transitions all unaffected voters prefer the more recent arrival.

#### A stream without observations.

Start at the base, and draw each new type $`v`$ independently with probability $`P(v)=\lambda^{h(v)}/Z`$, with $`\lambda\gt 1`$ and normalizer $`Z`$. Give repeated types fresh arrival labels. The rule never sees the types. Just before stream offer $`t`$, let $`B_t`$ denote the incumbent's set. Let $`X_{i,t}`$ be the indicator that, with its current history and private seed, the rule would keep the incumbent if exactly $`i`$ opposed. These are analysis variables, never queried by the adversary.

<a name="lem-round"></a>

#### Lemma 15

There are $`\lambda`$ and a length $`\ell`$, depending only on $`n`$ and $`\varepsilon`$, such that the following holds. Suppose the stream runs on a reach event $`\mathcal E`$ known to the adversary at a fixed starting date, and no further observations are made during its trial run. Take $`B_t=\emptyset`$ off this event. Then some deterministic local round $`t\le\ell`$ of the stream satisfies

```math
\text{(i)}\ \ \mathbb{E}\Bigl[\mathbf 1_{\mathcal E}\sum_{i\in B_t}(1-X_{i,t})\Bigr]\le\varepsilon \qquad\text{and}\qquad \text{(ii)}\ \ \mathbb{E}\bigl[\mathbf 1_{\mathcal E}|B_t|\bigr]\le\beta+\varepsilon,\quad \beta=\frac{n(D-1)}{2(n-1)}\le3,
```

provided the adversary has used at most $`k`$ looks so far.

**Proof.**

*(i)* Let $`\varphi(h)=Z\lambda^{-h}/(\lambda-1)`$. If the incumbent has height $`h`$, each child has probability $`\lambda^{h+1}/Z`$ and $`\varphi(h)-\varphi(h+1)=Z\lambda^{-h-1}`$. Thus the child at $`i`$ contributes $`-(1-X_{i,t})`$ to the conditional expected change. Other acceptances increase the potential by at most the potential of the offer. As $`\sum_v P(v)\varphi(h(v))=N/(\lambda-1)`$, on $`\mathcal E`$ we have

<a name="equation-15"></a>

```math
\mathbb{E}[\Delta\varphi\mid\text{past and rule seed}] \le-\sum_{i\in B_t}(1-X_{i,t})+\frac N{\lambda-1}.\tag{15}
```

The current stream draw is still independent under this conditioning. Multiply by $`\mathbf{1}_{\mathcal E}`$, take expectations and telescope over $`\ell`$ rounds. The average left side of (i) is at most $`\varphi(0)/\ell+N/(\lambda-1)`$. Choose $`\lambda`$ and then $`\ell`$ to make this at most $`\varepsilon`$. One fixed round attains at most the average.

*(ii)* At the global date of any such round, replay the prefix on a line with all earlier candidates at $`0`$, voter $`i`$ at $`1`$ and all other voters at $`2`$. Maintain the same earlier strict orders using ties and simulate exactly the same allowed feedback. Place the current offer at $`2`$ on all branches, with $`i`$ ranking it last among tied candidates. Only $`i`$ opposes. Its cost is $`1`$ and every earlier candidate costs $`2n-1`$. By [(14)](#equation-14),

```math
\mathbb{E}[\mathbf{1}_{\mathcal E}X_{i,t}]\le \frac{D-1}{2(n-1)} .
```

Indeed the expected cost is at least $`1+2(n-1)\mathbb{E}[\mathbf{1}_{\mathcal E}X_{i,t}]`$ even if we ignore excess costs off $`\mathcal E`$. Summing over $`i`$ and using (i) on the other part of $`|B_t|=\sum_{i\in B_t}((1-X_{i,t})+X_{i,t})`$ gives (ii). Finally $`\beta\le 2n/(n-1)\le3`$.

□

#### Two realizations of the stream.

In both metrics distinct voters are at distance $`2`$. All voter–candidate distances below are at least $`1`$ and vary by at most $`2`$ across voters for a fixed candidate. They extend consistently by setting the distance of distinct candidates $`c,c'`$ to $`\min_i(d(i,c)+d(i,c'))`$. To see this, form the graph with voter–voter and voter–candidate edges. A detour between voters through any candidate costs at least $`2`$, and changing voters cannot shorten a direct voter–candidate edge. Shortest paths therefore give exactly these distances, preserving all previous ones.

Fix the horizon $`T_0=1+(k+1)\ell`$ before choosing any test dates. Unused slots receive pads. In Metric I the first base has level $`1`$ and distances always equal levels except for pads. In Metric II, during each of the first $`k`$ stages, distances are the secondary values. If $`k=0`$, start directly in the final stream specified below. In stage $`s\le k`$ the current base level in Metric I is $`\alpha_s=1+4(s-1)`$, and in Metric II the base has distance $`3`$ from every voter.

#### The test in a stage.

Compute the round $`t_s`$ from Lemma [15](#lem-round) for the event $`\mathcal E_s`$ of reaching the stage. Use the distribution of a hypothetical uninterrupted stream, then run only its first $`t_s-1`$ offers. Before the next offer take one look. The rule is never informed of this test. Write $`B_s^\ast`$ for the observed type's set. The test offer replaces the hypothetical next draw.

- If $`B_s^\ast\ne\emptyset`$, stop this branch. In Metric I use pads from now on. In Metric II put $`i=\min B_s^\ast`$ and offer $`c^\ast`$ at distance $`3`$ from $`i`$ and $`1`$ from all others, then pad. Voter $`i`$ breaks the tie against the newcomer, which all others prefer. On this branch acceptance corresponds exactly to $`1-X_{i,t_s}`$. Thus the unconditional probability of stopping in this stage and accepting $`c^\ast`$ is at most $`\varepsilon`$ by part (i).

- If $`B_s^\ast=\emptyset`$, the incumbent is terminal. Offer a fresh base at distance $`\alpha_s+4`$ from everyone in Metric I and at distance $`3`$ in Metric II, except that the final reset in Metric II uses distance $`1`$. Everyone prefers the new base, breaking the Metric I tie in its favour. By Lemma [14](#lem-unan) it is installed.

Both metrics induce the same pairwise histories through the pre-offer state of each reached test. Between stages the only comparison involving the old incumbent is the unanimous reset. All orders extend consistently, for example by ordering by actual distance first and placing later stages first within ties across stages. Within stages use the common order above, placing the exceptional $`c^\ast`$ last in voter $`i`$'s tie. Comparisons with discarded candidates need not coincide across the two metrics. Reach probabilities and all pre-test distributions on reached branches are therefore common under a coupling. The tests are fixed in sequence from these distributions, without conditioning on a particular private state. A stage consumes at most $`\ell`$ offers including its reset or stop.

#### Final stream.

Let $`q`$ be the probability of passing all $`k`$ stages, equal to $`1`$ if $`k=0`$. On this event the new base has distance $`1+4k`$ in Metric I and $`1`$ in Metric II. In both metrics run a fresh stream with distances equal to levels starting at these respective bases. Break distance ties by the secondary value and then recency. Stop *before* the round from Lemma [15](#lem-round) for this reach event and pad to the horizon. This requires no look. Write $`B^\ast_{k+1}`$ for the unobserved set there. In particular the cost used on this event is the cost of an incumbent held after the final reset.

**Proof of the lower bound in Theorem [13](#thm-klooks).**

The optimum in Metric I is $`n`$. A stopped branch has final cost at least $`3n-2|B_s^\ast|`$. A branch passing every test has cost at least $`(3+4k)n-2|B^\ast_{k+1}|`$. Apply Lemma [15](#lem-round)(ii) on the reach events to obtain

<a name="equation-16"></a>

```math
D\ge3+4kq-\frac{2(k+1)(\beta+\varepsilon)}n .\tag{16}
```

In Metric II the optimum is at most $`n+2`$ on every path. On a stop, the existing incumbent costs $`5n-2|B_s^\ast|`$. We may lose this lower bound on acceptance, of total probability at most $`k\varepsilon`$. On passing all stages the final cost is at least $`3n-2|B_{k+1}^\ast|`$. Thus

<a name="equation-17"></a>

```math
D(n+2)\ge (5-2q)n-5nk\varepsilon-2(k+1)(\beta+\varepsilon).\tag{17}
```

For all $`q\in[0,1]`$, the maximum of $`3+4kq`$ and $`5-2q`$ is at least their common value at $`q=1/(2k+1)`$. For fixed $`k`$ the errors can be made arbitrarily small by choosing $`\varepsilon`$ small and $`n`$ large, uniformly over rules at the resulting horizon. This proves the claim, including $`k=0`$.

□

<a name="section-5-2"></a>

### 5.2  Observation delays

<a name="thm-delay"></a>

#### Theorem 16 (Sublinear delays)

If $`d=d(T)=o(T)`$, then $`\lim_{T\to\infty}D^{\rm del}(T,d)=5`$.

**Proof.**

Persistent random dictatorship gives the upper bound &#91;[6](#bib-fos26), Theorem 3.10&#93;. Fix $`k,n,\varepsilon`$. Space every real offer of the preceding construction, including the base, by inserting $`d`$ pads after it. Before each next real offer the adversary can see the outcome of the previous real offer, which is still the incumbent by unanimity. It ignores all feedback except the prescribed looks. Recompute the stream lemma for these actual dates and the rule for horizon $`T`$. Evaluate $`X_{i,t}`$ after all intervening pads. Pads can change the private state, but leave the potential unchanged. In the line replay they are just earlier candidates tied at $`0`$. Both estimates of the lemma therefore still hold. At most $`(d+1)T_0`$ rounds suffice, which fits for all sufficiently large $`T`$ since $`T_0`$ is independent of the rule and $`T`$. Pad any remaining slots. First take $`k`$ large and then choose $`\varepsilon`$ small and $`n`$ large in [(16)](#equation-16)–[(17)](#equation-17) to force any constant below $`5`$.

□

<a name="thm-long"></a>

#### Theorem 17 (Long delays)

For $`n,T\ge2`$ and $`d\ge\lfloor T/2\rfloor -1`$, a randomized rule achieves metric distortion at most $`4-3/n`$. Thus $`D^{\rm del}(T,d)\le4`$ in this range.

#### Comparison for small electorates.

For $`n\ge3`$, the proof of Theorem 3.10 in &#91;[6](#bib-fos26)&#93; gives $`(5n-2)/(n+2)`$ for persistent random dictatorship even with full feedback. Choosing the rule by electorate size therefore guarantees $`\min\{4-3/n,(5n-2)/(n+2)\}`$ here and for one public observation. The persistence bound is smaller for $`3\le n\le5`$, the two bounds coincide at $`n=6`$, and the redraw bound is smaller for $`n\ge7`$.

#### Why redraw the dictator?

With a long delay the proposer may learn about the initial dictator but cannot react to decisions made after the split. A fresh dictator can therefore evaluate new candidates on a stream fixed independently of that draw. The risk is that the best candidate has already disappeared. We separate initial dictators into two sets. For $`O`$ an optimum arrives after the split and is available to the new dictator. For $`S`$ a prefix optimum remains best and the new dictator may have to rely on the inherited incumbent. Keeping the initial dictator half the time limits that loss. The proof balances the two costs using the voter distances shared by all continuations.

**Proof.**

Run persistent random dictatorship with voter $`i`$ up to $`L=\lceil T/2\rceil`$. Toss a fair coin after round $`L`$. Either continue with $`i`$ or choose a fresh independent uniform voter $`j`$ to decide all remaining pairwise comparisons, starting with the actual incumbent. Fix the adversary's seed. Since $`L-1-d\le1`$ and $`x_1=c_1`$ is deterministic, the prefix through $`L`$ is fixed. At each prefix date persistent dictatorship gives distortion at most $`3-2/n`$ by the argument of &#91;[6](#bib-fos26), Proposition 3.8&#93;. Since $`T-1-d\le L`$, conditional on $`i`$ no suffix choice can affect subsequent offers. Both branches of the coin face the same fixed stream for that $`i`$.

Fix a round $`t\gt L`$ and use mean costs $`\mathrm{SC}/n`$. Let $`y`$ be a prefix optimum of mean cost $`A`$, $`x_i`$ the incumbent at $`L`$, and $`z_i`$ an optimum up to $`t`$ in the stream for $`i`$, of mean cost $`C_i`$. Write $`C=n^{-1}\sum_i C_i`$. Define

```math
S=\{i:C_i=A\},\quad O=[n]\setminus S,\quad p=|S|/n,\quad q=1-p.
```

On $`S`$ choose $`z_i=y`$. On $`O`$ the optimum must be a suffix arrival. Write $`d_i`$ for the realized metric, $`a_i=d(i,y)`$, $`b_i=d_i(i,z_i)`$, and $`r_i=n^{-1}\sum_\ell d(i,\ell)`$. Voter distances and all prefix distances are common across streams. For sets $`X,Y`$ use the unnormalized partial averages

```math
\langle v\rangle_{X}=\frac1n\sum_{i\in X} v_i,\qquad W_{XY}=\frac1{n^2}\sum_{i\in X,\,\ell\in Y}d(i,\ell),\qquad W=\frac1n\sum_i r_i=W_{SS}+2W_{SO}+W_{OO}.
```

Let $`h=1-1/n`$. Summing the triangle inequality through $`z_i`$ over *distinct* voter pairs gives $`W\le 2hC_i`$ for each $`i`$. Put $`e=2hC-W\ge0`$, $`H=\langle a_i-A\rangle_{S}`$ and $`J=\langle b_i-C_i\rangle_{O}`$. In the partial-average notation the expression inside the brackets is indexed by $`i`$. We will use

<a name="equation-18"></a>

```math
H\le W_{SO},\qquad W_{SS}\le2(p-1/n)A\quad\text{if }p\gt 0.\tag{18}
```

Indeed $`H=n^{-2}\sum_{i\in S,\ell}(a_i-a_\ell)`$, with the internal differences cancelling and each cross difference bounded by $`d(i,\ell)`$. Summing the triangle inequality via $`y`$ over distinct voters in nonempty $`S`$ gives $`W_{SS}\le2(p-1/n)\langle a_i\rangle_{S}\le2(p-1/n)A`$.

#### Costs of the two branches.

Let $`P`$ and $`R`$ be expected mean costs at $`t`$ given persistence and refresh respectively, averaging over the initial voter in both. A candidate held by a voter $`i`$ costs at most $`r_i`$ plus its distance to $`i`$. Under persistence that distance is at most both $`a_i`$ and $`b_i`$, so

<a name="equation-19"></a>

```math
P\le W+A,\qquad P\le W+C+H+J.\tag{19}
```

Under refresh, conditional on $`i\in O`$, the voter $`j`$ can obtain a candidate at least as close to $`j`$ as $`z_i`$, giving conditional expected mean cost at most $`W+C_i`$. For $`i\in S`$, $`j`$ can do at least as well in distance as $`x_i`$. Averaging over $`j`$ gives at most $`W+\mathrm{SC}(x_i)/n\le W+r_i+a_i`$. This uses only the incumbent available at the split. Hence

<a name="equation-20"></a>

```math
R\le W+C+H+W_{SS}+W_{SO} \le C+2W-W_{OO}.\tag{20}
```

#### Controlling the cross terms.

We claim that $`P+R\le(2+6h)C`$. When $`p=0`$, $`b_i\le C_i+r_i`$ by averaging $`b_i\le d(i,\ell)+d_i(\ell,z_i)`$ over all $`\ell`$. Thus $`J\le W`$ and [(19)](#equation-19)–[(20)](#equation-20) give $`P+R\le2C+3W\le(2+6h)C`$.

Suppose instead $`p\gt 0`$ and $`P+R\gt (2+6h)C`$. The first bound in [(19)](#equation-19) and the last in [(20)](#equation-20) give $`A\gt C+W_{OO}+3e`$. Also $`C\ge pA+qW/(2h)`$ and $`q\le h`$. Consequently

<a name="equation-21"></a>

```math
p(A-C)\le qe/(2h)\le e/2,\qquad p\lt 1/6,\qquad pW_{OO}\le e/2.\tag{21}
```

Indeed, $`3pe\lt p(A-C)\le e/2`$ forces $`e\gt 0`$ and $`p\lt 1/6`$.

For each $`i\in O`$ lower bound $`d_i(\ell,z_i)`$ by $`d(i,\ell)-b_i`$ for $`\ell\in S`$ and by $`b_i-d(i,\ell)`$ for $`\ell\in O`$. Summing gives

```math
(1-2p)\langle b_i\rangle_{O}\le C-pA-W_{SO}+W_{OO}.
```

Subtract $`(1-2p)(C-pA)`$ and rearrange to obtain

```math
\begin{aligned} (1-2p)(J+W_{SO}-W_{OO}) &\le 2p(C-pA-W_{SO}+W_{OO})\\ &=p(e+2C/n+W_{SS}-2pA+3W_{OO})\\ &\le p(e+3W_{OO})\le (p+3/2)e\\ &\le 3(1-2p)e . \end{aligned}
```

The last two lines use $`C\le A`$, [(18)](#equation-18) and [(21)](#equation-21). Combining the second bound in [(19)](#equation-19), the first in [(20)](#equation-20) and $`H\le W_{SO}`$ now yields

```math
P+R\le 2C+3W+J+W_{SO}-W_{OO}\le2C+3W+3e=(2+6h)C,
```

a contradiction. Thus the expected mean cost is $`(P+R)/2\le (4-3/n)C`$ at every required round, including when $`C=0`$.

□

<a name="prop-mid"></a>

#### Proposition 18 (Sharpness for the midpoint rule)

The bound $`4-3/n`$ is attained by the rule of Theorem [17](#thm-long) even on a fixed stream. Within the class that changes only the probability of persistence at the split, the best uniform guarantee over long delays is $`4`$.

**Proof.**

Take $`T=4n+2`$, $`d=L=2n+1`$ and persistence probability $`\theta\in[0,1]`$ chosen in advance. In both examples voters are at pairwise distance $`2`$. A private candidate for $`i`$ of level $`b`$ is at distance $`b`$ from $`i`$ and $`b+2`$ from all others. The metric extension argument from Section [5](#sec-metric) applies. Fill unused dates with pads.

First offer a candidate at distance $`1`$ from all voters, then one private candidate of level $`1`$ for each voter. Favour each voter's private candidate over the first in their tie. At the split voter $`i`$ holds her own candidate of mean cost $`3-2/n`$. In the suffix offer one private candidate of level $`3`$ for every voter. Voter $`j\ne i`$ now takes her own new candidate, breaking the distance-$`3`$ tie against the inherited incumbent. Voter $`i`$ would keep the incumbent. The optimum has mean cost $`1`$. On refresh the expected cost is $`5-4/n`$, so the ratio is

```math
B_1=5-4/n-(2-2/n)\theta.
```

For $`\theta=1/2`$ this is $`4-3/n`$.

For the second stream adapt the identification argument of &#91;[6](#bib-fos26), Proposition 4.8&#93;. Offer a candidate at distance $`4`$ from all voters, followed by the $`n`$ private candidates of level $`3`$. The incumbent at $`n+1`$ identifies $`i`$. By date $`n+2+d`$ this signal is available and exactly $`n`$ offers remain, including that date. Offer $`z`$ at distance $`3`$ from $`i`$ and $`1`$ from everyone else, then a private candidate of level $`1`$ for every $`j\ne i`$. Voter $`i`$ ranks her original private candidate above all new ties. Each other voter prefers her new private candidate to $`z`$ on a tie. These orders extend all earlier comparisons. The optimum is $`z`$ of mean cost $`1+2/n`$. Persistence costs $`5-2/n`$, and refresh costs $`3`$ in expectation. Thus

```math
B_2=\frac{3+(2-2/n)\theta}{1+2/n}.
```

The maximum of the ratios is at least $`(B_1+(1+2/n)B_2)/(2+2/n)=4-6/(n+1)`$. Letting $`n`$ grow proves the class lower bound even if $`\theta`$ depends on $`n,T,d`$. This does not give a lower bound of $`4`$ for unrestricted rules.

□

<a name="cor-public"></a>

#### Corollary 19 (The cost of hiding the observation time)

With pairwise ballots, one publicly scheduled look allows distortion at most $`4-3/n`$ for any electorate of size $`n\ge2`$. Over all horizons and electorates the optimum is at most $`4`$ for a public time and at least $`13/3`$ for a hidden time.

**Proof.**

Place the split in Theorem [17](#thm-long) at the announced date. The prefix is fixed and, conditional on the initial dictator, the suffix is fixed independently of the refresh coin and second dictator. These are the only timing properties used in the proof. The lower bound for a hidden time is Theorem [13](#thm-klooks). The upper bound also applies with full rankings by ignoring the extra comparisons.

□

<a name="section-6"></a>

## 6  What remains open

For pairwise ballots the timing separation is strict in the worst case over electorates and horizons. With full rankings the public-time upper bound still applies, but the argument for the hidden-time lower bound no longer works.

1. Determine the leading constant of full-feedback welfare distortion. The two-bloc family attains $`\kappa`$ for even electorates and the uniform upper coefficient is $`\rho`$. Which other streams can force a larger coefficient?

2. For two voters and two hidden looks, narrow the gap between the leading coefficients $`1/\sqrt2`$ and $`4`$ in [(5)](#equation-5). Determine the order for $`(\log_2 m)/3\lt k\lt m^{1/4}`$, where Theorem [9](#thm-many) leaves a gap. Can the dependence on $`n`$ be improved for a single look?

3. Is the pairwise metric optimum with one hidden look strictly below $`5`$? The present interval is $`[13/3,5]`$. The lengths used in the lower bound grow rapidly with $`n`$, which also leaves a finite-horizon question.

4. For $`d=\lfloor cT\rfloor`$ with $`0\lt c\lt 1`$, determine the limiting metric optimum. The upper bound of $`4`$ for $`c\ge1/2`$ is sharp for the midpoint rule, but we lack a matching lower bound over all rules.

5. With full rankings and adaptive metric arrivals, the randomized interval $`[3,2+\sqrt5]`$ in &#91;[6](#bib-fos26)&#93; remains a separate question. Our two-metric construction uses the restriction to incumbent–challenger comparisons.

#### Reproducibility and provenance.

`verify_welfare.py` checks the attacks at every test date for small horizons, the coupling, Table [2](#tab-num), the interval estimate of Theorem [9](#thm-many), metric comparisons and midpoint examples. `check_hidden_looks.py` tests Lemma [8](#lem-match) and Section 3.2. `check_growing_looks.py` tests both lower bounds in Theorem [9](#thm-many). Assuming [(19)](#equation-19) and [(20)](#equation-20), `check_long_delay.py` tests the subsequent cost inequality by linear programming for $`2\le n\le12`$. It does not simulate voting or timing. These finite checks cannot prove the theorems. The draft, arguments and checks were developed with Claude (Anthropic) and OpenAI Codex, including AI subagents. Independent human verification and author approval are pending.

<a name="references"></a>

## References

<a name="bib-abeps18"></a>

**&#91;1&#93;** E. Anshelevich, O. Bhardwaj, E. Elkind, J. Postl, and P. Skowron. Approximating optimal social choice under metric preferences. *Artificial Intelligence*, 264:27–51, 2018. [doi:10.1016/j.artint.2018.07.006](https://doi.org/10.1016/j.artint.2018.07.006).

<a name="bib-afsv21"></a>

**&#91;2&#93;** E. Anshelevich, A. Filos-Ratsikas, N. Shah, and A. A. Voudouris. Distortion in social choice problems: The first 15 years and beyond. In *Proceedings of the 30th International Joint Conference on Artificial Intelligence (IJCAI)*, pages 4294–4301, 2021. [doi:10.24963/ijcai.2021/589](https://doi.org/10.24963/ijcai.2021/589).

<a name="bib-bey20"></a>

**&#91;3&#93;** O. Ben-Eliezer and E. Yogev. The adversarial robustness of sampling. In *Proceedings of the 39th ACM SIGMOD-SIGACT-SIGAI Symposium on Principles of Database Systems (PODS)*, pages 49–62, 2020. [doi:10.1145/3375395.3387643](https://doi.org/10.1145/3375395.3387643).

<a name="bib-bchlps15"></a>

**&#91;4&#93;** C. Boutilier, I. Caragiannis, S. Haber, T. Lu, A. D. Procaccia, and O. Sheffet. Optimal social choice functions: A utilitarian view. *Artificial Intelligence*, 227:190–213, 2015. [doi:10.1016/j.artint.2015.06.003](https://doi.org/10.1016/j.artint.2015.06.003).

<a name="bib-ekps22"></a>

**&#91;5&#93;** S. Ebadian, A. Kahng, D. Peters, and N. Shah. Optimized distortion and proportional fairness in voting. In *Proceedings of the 23rd ACM Conference on Economics and Computation (EC)*, pages 563–600, 2022. [doi:10.1145/3490486.3538339](https://doi.org/10.1145/3490486.3538339).

<a name="bib-fos26"></a>

**&#91;6&#93;** K. Fujii, Y. Oh, and S. Sakaue. Stay or switch? Metric distortion with online candidate arrivals. [arXiv:2611.30683](https://arxiv.org/abs/2611.30683), 2026.

<a name="bib-gss26"></a>

**&#91;7&#93;** M. Ghasemi, M. Seddighin, and S. Seddighin. Distortion in online voting. [arXiv:2611.25709](https://arxiv.org/abs/2611.25709), 2026.

<a name="bib-pr06"></a>

**&#91;8&#93;** A. D. Procaccia and J. S. Rosenschein. The distortion of cardinal preferences in voting. In *Cooperative Information Agents X*, Lecture Notes in Computer Science, pages 317–331. Springer, 2006. [doi:10.1007/11839354_23](https://doi.org/10.1007/11839354_23).

<a name="bib-vit85"></a>

**&#91;9&#93;** J. S. Vitter. Random sampling with a reservoir. *ACM Transactions on Mathematical Software*, 11(1):37–57, 1985. [doi:10.1145/3147.3165](https://doi.org/10.1145/3147.3165).
