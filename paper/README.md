# Judgment as a First-Class Primitive: A Rigor-Deficit Account of Agentic AI Failure

**Connor Doherty** — Harvard University
**Open-access technical report** — May 2026

[Read on GitHub (markdown)](judgment-as-a-first-class-primitive.md) · [PDF](judgment-as-a-first-class-primitive.pdf)

---

## Abstract

Frontier AI agents fail on judgment-intensive tasks not because the underlying models lack capability, but because agent architectures do not force those models to apply capability with structural discipline — the rigor deficit. In a pre-registered, blinded four-condition comparison (n=30) scored by raters from two laboratories (Claude and GPT-5), a structured judgment scaffold delivers a Workflow-over-chain-of-thought lift of +2.40 points under the primary rater and +4.27 under the cross-lab rater on a 15-point rubric (Cohen's *d* = 2.31 and 2.48; 95% bootstrap CIs non-overlapping with zero). The same scaffold adds approximately zero on Execution tasks where problem and solution are fully specified, and the lift survives paired-sample format-stripping on every rubric dimension under both raters — falsifiability anchors that rule out verbosity-, formatting-, and rater-bias-based accounts.

The paper additionally identifies the **Direction-Layer Ground Truth Problem**: a structural property of direction-finding tasks that prevents pre-specification of ground truth and renders standard evaluation infrastructure blind to rigor failures at the layer where consequential value is generated. Anchors, prompts, rater specs, and the full response corpus are pre-registered and released for independent re-scoring. The paper argues, as a predicted implication with named testable sub-claims, that this compression of the most expensive labor band in knowledge work is the next meaningful unlock from agentic AI.

---

## Contributions

1. A three-level task taxonomy — Direction-finding (L1), Solution-selection (L2), Execution (L3) — that isolates the layers at which rigor is load-bearing.
2. The Direction-Layer Ground Truth Problem and the evidence strategy it forces any researcher of judgment to adopt.
3. Empirical results from a pre-registered, blinded four-condition comparison on Principal-band product judgment tasks (n=30), scored by two independent frontier-model raters from separate laboratories.
4. A predicted Principal-band judgment-work compression argument naming testable sub-claims.

## Reproducibility

All evaluation code, scoring rubrics, raw rater outputs, and the full blinded response corpus are in this repository. See the top-level [README](../README.md) for the three-level reproduction ladder (regenerate figures from saved JSON; re-score the existing blinded responses; generate fresh responses).

## Status

Released as an open-access technical report alongside the data and evaluation code. Not peer-reviewed. Independent re-scoring and replication are explicitly invited — open an issue on the repository.

## Citation

```bibtex
@techreport{doherty2026rigordeficit,
  title       = {Judgment as a First-Class Primitive: A Rigor-Deficit Account of Agentic AI Failure},
  author      = {Doherty, Connor},
  year        = {2026},
  month       = {May},
  institution = {Harvard University},
  type        = {Technical report},
  url         = {https://github.com/cdoher01/agentic-decision-science}
}
```

A Zenodo DOI will be added here once the v0.1.0 release is minted.

## License

Paper content (this directory) is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code and evaluation artifacts in the rest of the repository are licensed under Apache 2.0.
