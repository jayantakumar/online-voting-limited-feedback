# Online Voting with Limited Adversarial Feedback

**Working paper · Second revision · Awaiting independent review**

[Read the manuscript](paper.pdf) · [LaTeX source](paper.tex) · [Review notes and responses](REVIEW.md)

An online voting rule can keep the incumbent or switch to the latest proposal. Discarded proposals cannot return. We study how knowing when a proposer will observe the incumbent changes the guarantees available to the voting rule.

## Results under review

| Question | Result in this draft | Location |
| --- | --- | --- |
| Can a second hidden observation change the welfare exponent? | For any fixed electorate of at least two voters and any fixed positive observation budget, optimal distortion has order $\sqrt m$. Later observation dates may depend on earlier outcomes. | Theorem 7 and Lemma 8 |
| What if disclosure dates are public? | A budget of $k$ scheduled looks permits welfare distortion at most $\min\{m,n(k+1)\}$. | Theorem 10 |
| How much can full feedback cost? | Optimal welfare distortion has order $m$. The uniform upper coefficient is about 0.83629. | Theorem 2 |
| What changes under pairwise metric voting? | A single public look permits at most $4-3/n$. One hidden look forces at least $13/3$ in the worst case over electorates and horizons. | Theorem 13 and Corollary 19 |

Here $m$ counts candidates and $n$ counts voters. Welfare uses strict rankings and unit-sum utilities committed before the current choice. The metric model uses only incumbent–challenger comparisons and evaluates every round.

## Review priorities

- Check the conditioning in Lemma 8 when an observation changes the next observation date.
- Check the two metrics and the cost of the incumbent after the last reset in Theorem 13.
- Check the finite-electorate bound in Theorem 17 and the scope of the tight examples in Proposition 18.
- Recheck prior work before making any priority claim. Section 6 lists open problems.

## Reproduce the checks

Run from the repository root with Python 3.10 or later. The first two scripts use only the standard library. The optional linear programs require NumPy and SciPy.

~~~sh
python3 verify_welfare.py
python3 check_hidden_looks.py
python3 check_long_delay.py
~~~

Compare the output with [welfare and metric examples](verification.txt), [hidden observations](hidden_looks.txt), and [long delays](long_delay.txt). The last check uses floating-point optimization. All three are finite diagnostics. The general claims depend on the mathematical proofs.

## Build the paper

Use a TeX installation with pdfLaTeX and the packages listed in the preamble, including TikZ, Latin Modern and microtype.

~~~sh
mkdir -p build
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build paper.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build paper.tex
~~~

The compiled copy is in `build/paper.pdf`. The tracked PDF is the manuscript supplied for review.
