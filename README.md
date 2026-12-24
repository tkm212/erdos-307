# Erdős problem 307

**[Read the six-page preprint (PDF)](paper/Erdos307.pdf)** · [LaTeX source](paper/Erdos307.tex) · [Reproduction instructions](paper/Reproduce.md)

*Counting coprime collisions of the arithmetic derivative on squares*  
Tomas Kennedy-Martin and ChatGPT (OpenAI) · 24 December 2026

Can the reciprocal sums of two finite sets of primes multiply to one? This preprint proposes a bound on the number of possible solutions by product height. The existence question remains open. The proof awaits independent review.

For combined product at most $X$, Theorem 1 gives the proposed upper bound

$$
B(X)\leq \sqrt{X}\exp\!\left[-\left(\frac{1}{\sqrt{3}}-o(1)\right)\sqrt{\log X\log\log X}\right].
$$

The key step in Lemma 4 recovers a factor from a short interval for a rational number when a divisor of suitable size is missing. Theorem 6 treats a fixed number of primes on one side. Propositions 7 and 8 explain why two-way modular reconstruction can give false agreement.

The Python checks in [paper](paper/) test finite examples of the supporting lemmas. The asymptotic bound is a mathematical argument and has not been formally verified. Feedback on Lemma 4 and Proposition 5 is especially welcome.
