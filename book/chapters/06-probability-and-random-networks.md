# Chapter 6 — Probability and random aviation networks

**Reader navigation:** [← Previous chapter](./05-weighted-networks.md) · [Contents](../outline.md) · [Next chapter →](./07-community-structure.md)

Instructional draft. Prerequisites: Chapters 1–5. Use the pinned historical OpenFlights graph as the recurring empirical example. All generated graphs are counterfactual statistical models, not airline schedules. Finite local regression checks are recorded in [BOOK-R06](../../laboratories/flight_routes/BOOK-R06.md); independent empirical replication remains separate.

## 6.1 Learning objectives
Distinguish observed topology from a probability model; derive the directed Bernoulli graph degree distribution and its moments; distinguish independent-edge and degree-preserving null models; examine small-world and preferential-attachment hypotheses; explain how imperfect surveillance changes an observed network.

## 6.2 From observed topology to probability
Chapter 5 treated weights and adjacency as recorded quantities. A probability model instead describes how an uncertain or counterfactual graph might be generated. An adjacency entry in the historical graph is a fixed recorded value. A random graph instead specifies a distribution over possible adjacency matrices. The empirical density is a descriptive statistic; it becomes a probability parameter only under a declared model. The pinned worldwide graph has $n=3330$ vertices and $m=37273$ directed non-self arcs (Chapter 5, previously computed; independent replication pending).

**Definition 6.1 (Directed independent-edge model).** Let $A_{ij}\sim\mathrm{Bernoulli}(p)$ independently for $i\ne j$, with $A_{ii}=0$. The directed Erdős–Rényi model $G(n,p)$ has $N=n(n-1)$ possible arcs.

**Proposition 6.1 (Edge and degree distributions).** The random edge count $M$ and outgoing degree $K_i$ satisfy

$$
\begin{aligned}
M&\sim\mathrm{Binomial}(N,p),&
K_i&\sim\mathrm{Binomial}(n-1,p),\\
\mathbb E[M]&=Np,&
\mathbb E[K_i]&=(n-1)p,\\
\mathrm{Var}(M)&=Np(1-p),&
\mathrm{Var}(K_i)&=(n-1)p(1-p).
\end{aligned}
$$

These identities follow from independence and the Bernoulli moments.

## 6.3 Calibrating a null model to the worldwide routes
Calibrate the connection probability using the observed density:

$$
\widehat p=\frac{m}{n(n-1)}
=\frac{37273}{3330\times3329}
\approx0.0033623.
$$

The expected outgoing degree under this calibrated model is

$$
(n-1)\widehat p=\frac mn\approx11.19.
$$

The model assigns the same connection probability to Frankfurt, Atlanta, Nantucket and every other vertex. This deliberately ignores geography, airline economics and hub structure. It is a reference distribution, not a realistic generator of aviation services.

For $k=0,\ldots,n-1$,

$$
\Pr(K_i=k)=\binom{n-1}{k}p^k(1-p)^{n-1-k}.
$$

For large $n$ and small $p$, with $\lambda=(n-1)p$ fixed, the degree probability converges to the Poisson probability:

$$
\Pr(K_i=k)\longrightarrow
\frac{e^{-\lambda}\lambda^k}{k!}.
$$

Derive this limit by writing the binomial coefficient as a falling factorial divided by $k!$ and using

$$
\left(1-\frac{\lambda}{n-1}\right)^{n-1}
\longrightarrow e^{-\lambda}.
$$

The approximation must be checked in the relevant range; tail accuracy is not guaranteed by matching means.

Worked comparison: the previous worldwide analysis reports FRA out-degree 239 and ATL 217. Both greatly exceed the null mean of 11.19. This is a descriptive contrast, not a computed p-value. Estimate or calculate tail probabilities using stable log-scale arithmetic in the Codex laboratory; account for inspecting many airports and estimating $p$ from the same graph. No significance conclusion is asserted here.

## 6.4 Fixed-edge and degree-preserving null models
**Definition 6.2 (Fixed-edge null model).** In $G(n,m)$, sample exactly $m$ of $N$ possible ordered arcs uniformly without replacement. For any vertex, outgoing degree has a hypergeometric distribution with population size $N$, marked items $n-1$ and draws $m$. Its mean is $m/n$. More explicitly, for feasible integer $k$,

$$
\Pr(K_i=k)=
\frac{\binom{n-1}{k}\binom{N-(n-1)}{m-k}}{\binom{N}{m}}.
$$

Unlike $G(n,p)$, total edge count is fixed.

A directed degree-preserving null model retains all in/out degrees. Select distinct arcs $(a,b)$ and $(c,d)$ and propose the replacement

$$
\{(a,b),(c,d)\}
\longrightarrow
\{(a,d),(c,b)\}.
$$

Reject self-loops, duplicates and unchanged proposals.

**Proposition 6.2 (Degree-preserving swap).** Each accepted swap preserves the two outgoing and two incoming contributions, because the multiset of source vertices and the multiset of destination vertices are unchanged. The invariant does not establish adequate mixing or uniform sampling. Record burn-in, rejection rates, seeds and diagnostics; do not silently impose connectedness. Compare the regional17 and worldwide networks under explicitly chosen constraints.

## 6.5 Small-world and preferential-attachment models
For an undirected comparison, symmetrize the historical graph by taking an edge if either direction is present, then compute clustering and characteristic path length on the largest connected component. A Watts–Strogatz model begins from a ring lattice with even neighborhood degree and rewires eligible edges with probability $\beta$; report the precise implementation and avoid comparing its undirected statistics directly with directed ones. Small-world evidence requires both relatively high clustering and short paths relative to an appropriate null, not simply a dense regional sample.

A Barabási–Albert model grows an undirected graph by adding vertices with a fixed number of attachments, chosen preferentially according to existing degree. This is a mechanistic hypothesis, not proof that airlines create routes by preferential attachment. Geographic and institutional constraints can produce different distributions. Fit competing tail models and report cutoff sensitivity; a straight line on a log-log plot is not sufficient evidence of a power law.

Guimera et al. (2005), pp. 7794–7795, report historical city-network clustering and short paths relative to randomization and a truncated degree tail. Their city aggregation and source window differ from OpenFlights. Barrat et al. (2004), p. 3747, describe a historical airport network with heterogeneous degree. Do not claim replication without matching the data and definitions. Primary-source locators for random graph model history remain pending.

## 6.6 Reception as an observation process
Let $T$ denote an eligible transmitted position message and $R$ successful recording by a particular receiver.

**Definition 6.3 (Conditional reception probability).** Define $p=\Pr(R=1\mid T,\mathrm{context})$. Context may include distance, traffic, receiver state and interference.

**Proposition 6.3 (Geometric waiting time).** Under independent eligible trials with constant $0<p\le1$, let $X$ be the trial index of first reception. Then

$$
\Pr(X=i)=p(1-p)^{i-1},\quad i=1,2,\ldots,\qquad
\mathbb E[X]=\frac1p.
$$

The first $i-1$ trials must fail and the last must succeed. The mean follows by summing the geometric survival probabilities $\Pr(X>j)=(1-p)^j$ for $j\ge0$. This is the geometric model in Rahman et al., section 3, Eq. (4), DOI 10.59490/joas.2024.7895. At nominal interval $\delta=0.5\,\mathrm{s}$, the idealized mean time from immediately before the first trial interval to success is $\delta/p$. Jitter and correlated loss complicate interpretation.

Hypothetical Boston-area teaching receiver: $p=0.8$, independent trials. The probability of missing three consecutive eligible messages is

$$
(1-p)^3=(0.2)^3=0.008.
$$

This is model-conditional, not a measured Boston reception rate. Observation counts alone do not identify $p$. Distinguish no transmission, failed reception and unavailable data. Use synthetic message sequences or authorized archives, not operational coverage inference.

## 6.7 Laboratory and further analysis
The implemented weighted/null laboratory and finite regression scope are listed in [BOOK-R06](../../laboratories/flight_routes/BOOK-R06.md). The current checks cover small exact graph cases, degree-preserving swap invariants, modularity identities, and seeded model boundaries. Full-worldwide model comparisons, multi-seed uncertainty summaries, stable tail-probability calculations, and an independent implementation remain future empirical work. For sparse independent-edge simulation, avoid materializing an unnecessary dense matrix and report complexity. For reception, use simulated Bernoulli trials and geometric waiting times; do not interpret them as measured reception performance.

## Exercises and answers
**1.** Derive the expectation and variance of the edge count $M$ using the sum of $N$ independent Bernoulli variables:

$$
\begin{aligned}
\mathbb E[M]&=Np,\\
\mathrm{Var}(M)&=Np(1-p).
\end{aligned}
$$

**2.** Derive the expected outgoing degree under the fixed-edge model. Each of the $n-1$ possible outgoing arcs has inclusion probability $m/N$. By linearity of expectation,

$$
\mathbb E[K_i]=(n-1)\frac{m}{N}=\frac mn.
$$

**3.** Why is the seven-airport complete induced graph unsuitable for estimating a worldwide connection probability? Its airport selection is not representative.

**4.** Show that the directed swap preserves degree: each source retains one arc and each destination retains one incoming arc.

**5.** For reception probability 0.8, find the geometric probability of first reception on trial 3:

$$
\Pr(X=3)=0.8(0.2)^2=0.032.
$$

**6.** Explain why a log-log degree plot cannot establish a generative mechanism: multiple mechanisms and finite-size distributions can yield similar plots.

## Chapter synthesis

Null models establish a reference distribution for network properties, while reception models describe uncertainty in observation. Neither makes a recorded graph an unbiased representation of the underlying system. Chapter 7 uses explicit null comparisons to examine community structure rather than treating visually dense groups as statistical evidence.

## Review gate
The finite weighted/null regression methods passed in the combined 43-test run recorded in [BOOK-R06](../../laboratories/flight_routes/BOOK-R06.md). Worldwide metrics, empirical partition results, primary-source locators for random-graph history, independent review, and full-scale model validation remain open.

---

**Reader navigation:** [← Previous chapter](./05-weighted-networks.md) · [Contents](../outline.md) · [Next chapter →](./07-community-structure.md)
