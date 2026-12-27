<!-- Generated from catalog.json with tools/build.py. See CONTRIBUTING.md. -->

[![Rocky Ding’s AI4Science Superpower](docs/assets/banner.svg)](https://wethinkin.github.io/rocky-ding-ai4science-superpower/)

[简体中文](README.zh-CN.md) · [Research Platform](https://wethinkin.github.io/rocky-ding-ai4science-superpower/) · [Review records](REVIEWS.md) · [Lean rechecks](verification/README.md) · [Propose a problem](https://github.com/WeThinkIn/rocky-ding-ai4science-superpower/issues/new)

Rocky Ding leads a team that builds AI agent clusters in-house to push the frontiers of mathematics, physics and AI. After each round of calculations, mathematical review and formal verification, the agents revise their plans, redistribute tasks and refine their reasoning. This feedback helps the clusters evolve as they tackle new problems.

**Reproduce a proof, challenge an assumption or propose a problem. Join us as we work toward artificial general intelligence (AGI).**

## From an open problem to a reproducible result

1. **Planning and literature review**<br>
   Research agents review primary sources, check which results apply and plan the steps needed to solve the problem.
2. **Computation and proof**<br>
   The agents use numerical and symbolic calculations to find patterns, derive formulas and prove the lemmas needed for the argument.
3. **Testing and review**<br>
   The agents test formulas on examples and edge cases, then review the logic of each proof. Formalization agents write Lean 4 proofs for the kernel to check.
4. **Papers and reproducible code**<br>
   Research agents write the paper and provide the proof code, instructions and verification reports so readers can reproduce the results.

## AI model peer review

| Research project | GPT-6.3-Astra | Kimi K3 |
| --- | :---: | :---: |
| [Hoffman switching](https://github.com/WeThinkIn/hoffman-switching-lean4) | [✅ Passed](REVIEWS.md#hoffman) | [✅ Passed](REVIEWS.md#hoffman) |
| [Arithmetic theta series](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar) | [✅ Passed](REVIEWS.md#theta) | [✅ Passed](REVIEWS.md#theta) |

A check mark means the project passed review by that model. Rocky Ding confirms the local results. Detailed records remain private. Model review, Lean kernel checking and journal peer review are separate processes.

## Mathematics

### [Hoffman’s switching problem for sign matrices](https://github.com/WeThinkIn/hoffman-switching-lean4)

**Spectral graph theory and matrix analysis** · [Zenodo preprint](https://doi.org/10.5281/zenodo.25594660) · 2026-12-24

*Can we choose which rows and matching columns of a symmetric sign matrix to negate so that, after adding the all-ones matrix, the i-th largest eigenvalue stays under control?*

For every positive index i, a suitable switch gives an upper bound depending only on i and the original i-th largest eigenvalue. This holds for every matrix size n ≥ i, with either sign allowed on the diagonal. The bounding function can be taken nondecreasing and zero on nonpositive inputs.

$$
\min_D \lambda_i(DRD+J_n) = \min_{s\in\lbrace -1,1\rbrace^n} \lambda_i(R+ss^{\mathsf T}) \le F_i(\lambda_i(R)).
$$

Here R is a symmetric sign matrix, D is a diagonal sign matrix, Jₙ is the all-ones matrix and s is a sign vector. The eigenvalues are ordered from largest to smallest, with multiplicity.

A deterministic algorithm also chooses a single switch that gives explicit upper bounds at all indices simultaneously. The five-cycle example shows why this need not give a minimum at every index.

**Lean 4.33.1** · [`HoffmanReview.hoffman`](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/Review/Lean/ReviewStatement.lean#L136-L146)

Verification covers 78 modules, 60 original signatures and axiom reports for 150 theorems. It also replays the declarations in a fresh Lean kernel. To recover Alan J. Hoffman’s question (ICM 1974, item 6), set the threshold t in the Lean statement to the original i-th largest eigenvalue x. The separate enumeration in Appendix C lies outside the Lean proof.

[Original statement](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/HoffmanRoots.lean#L38-L96) · [All indices at once](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/Review/Lean/ReviewUniform.lean#L80-L89) · [Reading guide](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/READING_GUIDE.md) · [Reproduce](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/REPRODUCE.md) · [Project report](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/verification/ReleaseBuild.json) · [Try the example](https://wethinkin.github.io/rocky-ding-ai4science-superpower/#demo-hoffman)

### [Linear relations among lattice theta series](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar)

**Number theory and arithmetic geometry** · [Zenodo preprint](https://doi.org/10.5281/zenodo.23938214) · 2026-11-04

*Can finitely many coefficients detect every complex linear relation among infinite theta series?*

For any nonempty finite family of positive-definite even integral lattices of the same rank, an explicit cutoff suffices. At that cutoff and above, the rational coefficient matrix has exactly the same complex kernel as the map defined by the full formal series.

$$
\ker \Theta_A = \ker\bigl(M_B(A) \otimes_{\mathbb Q} \mathbb C\bigr) \qquad (B \ge B_0(A)).
$$

The map Θ sends a weight vector to the corresponding linear combination of theta series. Each column of the matrix lists the coefficients of one series in degrees 0 through B.

The construction gives a basis of relations with rational entries. It also selects a basis from the input series in which every input series has unique rational coordinates.

**Lean 4.33.1** · [`ArithmeticThetaSharpKernelR0195.sharp_matrix_kernel`](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/Lean/SharpMatrixKernelR0195.lean#L15-L48)

The original formalization contains 1,199 proof modules. Exact-type and axiom checks for 103 theorems cover 13 source requirements. The original Lean proof is complete. Whole-paper semantic review and registration of the separate Palomar adaptation remain in progress.

[Basis and reconstruction](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/Lean/ConservativeImageConsumerR0268.lean#L78-L110) · [Geometric construction](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/Review/Lean/ReviewMainTheorems.lean#L78-L101) · [Reading guide](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/READING_GUIDE.md) · [Reproduce](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/REPRODUCE.md) · [Project report](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/verification/StatementReadabilityCompletionAudit.json) · [Try the example](https://wethinkin.github.io/rocky-ding-ai4science-superpower/#demo-theta)

## Physics

No physics results have been listed yet.

## Research with us

When reporting a discrepancy, include the theorem name and commit. For a new conjecture, share a precise statement and a primary source.

[Open an issue](https://github.com/WeThinkIn/rocky-ding-ai4science-superpower/issues/new) · [Contributing](CONTRIBUTING.md) · [Project data](catalog.json)

## License

This research platform is licensed under [Apache-2.0](LICENSE). Linked papers and repositories retain their own terms.
