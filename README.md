# Online Voting with Limited Adversarial Feedback

**Zeno Sama** · Working paper · Sixth revision · 26 December 2026

**[Read the full paper on GitHub](paper.md)** · [PDF](paper.pdf) · [Offline HTML](paper.html) · [LaTeX](paper.tex) · [Review notes](REVIEW.md) · [Citation](CITATION.cff)

A committee can keep its current choice or replace it with the newest proposal. A discarded proposal cannot return. How much worse can the outcome get if the person proposing the next candidate can see past decisions? Welfare is the sum of voters' utilities. To measure the loss, we compare the expected welfare of the best candidate on each realized stream with the expected welfare of the final choice.

This AI-assisted working paper awaits independent human verification. The [review notes](REVIEW.md) describe the checks and their limits.

The Markdown edition includes the proofs, cross-references, tables, and figure. For a standalone reading view, download [paper.html](paper.html) using **Download raw file** and open it in a modern browser. Its contents, MathML, and diagram work offline. The source for all three editions is [paper.tex](paper.tex) at the same commit.

## How much does a second hidden observation cost?

For two voters, a second hidden observation **doubles the leading term**. [Theorem 7, equation (5)](paper.md#equation-5) gives

```math
  \lim_{m\to\infty}\frac{U_1(2,m)}{\sqrt m}=\sqrt2,\qquad
  \lim_{m\to\infty}\frac{U_2(2,m)}{\sqrt m}=2\sqrt2 .
```

Both limits hold when the proposer chooses the dates secretly in advance or can adapt the second date. In the two-look lower bound the first observation tells the proposer which side to oppose. Four disjoint target events for each side force a survival probability of at least $(8-o(1))/D$ for a rule with distortion $D$. The second observation lets the proposer test that survival, bounding it above by $(1+o(1))D/m$ in the relevant range. See the [review notes](REVIEW.md#priority-checks) for how the separate adversaries constrain the same rule and what the [finite checks](two_voters.txt) establish.

## When does feedback change the answer?

The proposer can observe the committee's choice up to $k$ times, at dates hidden from the committee.

For a fixed electorate of $n\ge2$ voters and $m$ candidates, [Theorem 9](paper.md#thm-many) gives two different thresholds under strict rankings and unit-sum utilities committed on arrival.

- The ratio of optimal welfare distortion to $\sqrt m$ tends to infinity exactly when $k$ tends to infinity. Even $k=\lceil\log_2\log_2 m\rceil$ raises the order to $\sqrt{m\log m}$.
- Distortion is eventually at least $m^{1/2+\epsilon}$ for some fixed $\epsilon\gt 0$ exactly when $k=\Omega(\log m)$.

Write $k_0=(\log_2 m)/3$. Theorem 9 gives matching bounds over the full range of budgets.

| Hidden observations | Optimal order for fixed $n$ |
| --- | --- |
| $1\le k\le k_0$ | $\Theta_n(2^{k/2}\sqrt m)$ |
| $k_0\lt k\lt m$ | $\Theta_n(m^{2/3}(1+k-k_0)^{1/3})$ |

The constants are uniform in $m$ and $k$. For example, a bounded number of looks above $k_0$ still gives order $m^{2/3}$. At $k=\lceil 2k_0\rceil$ the order becomes $m^{2/3}(\log m)^{1/3}$.

The lower bound uses a schedule that the proposer can fix secretly before play. It can adapt future offers to the observed incumbents. The upper bound allows the proposer to choose later dates adaptively. Thus for fixed $n$ hiding the dates already suffices for this order. With two voters, one public look permits distortion at most four, while one hidden look forces order $\sqrt m$.

## Other results

| Question | Result in this draft | Location |
| --- | --- | --- |
| What if disclosure dates are public? | At most $\min\lbrace m,n(k+1)\rbrace$ for welfare. | [Theorem 10](paper.md#thm-wdelay) |
| What can full feedback cost? | Welfare distortion has order $m$. The uniform upper coefficient is about 0.83629. | [Theorem 2](paper.md#thm-main) |
| What changes under pairwise metric voting? | A single public look permits at most $4-3/n$. One hidden look forces at least $13/3$ in the worst case over electorates and horizons. | [Theorem 13](paper.md#thm-klooks) and [Corollary 19](paper.md#cor-public) |

## Reproduce the checks

Run from the repository root with Python 3.10 or later and Make. The exact checks use only the standard library. They compare fresh output with [welfare and metric checks](verification.txt), [hidden looks](hidden_looks.txt), [two-voter constants](two_voters.txt), and [growing budgets](growing_looks.txt).

~~~sh
make check
~~~

The optional [long-delay relaxation](long_delay.txt) uses floating-point optimization. The pinned dependencies were tested with Python 3.11.

~~~sh
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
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
