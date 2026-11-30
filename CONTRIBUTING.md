# Contributing to Awesome AI Social Simulation

Thank you for helping keep **Awesome AI Social Simulation** high-signal, accurate, and up to date!

## Curation Standards

To keep this repository genuinely useful rather than a noisy preprint dump, every submitted paper, model, dataset, or platform should satisfy **at least one** of the following:

1. **Empirical Grounding**: Validated against real human behavioral data, laboratory/field experiments, or established social science phenomena (rather than anecdotal prompt case studies alone).
2. **High Engineering / Open-Source Value**: Reproducible, well-documented open-source behavioral foundation models, training corpora, benchmarks, or multi-agent simulation engines.
3. **Landmark Methodology or Critique**: Foundational frameworks, surveys, or rigorous failure-mode studies (e.g., alignment tax, Sim2Real gap, consensus collapse, causal drift, robustness audits).

## How to Add an Entry

This repository generates `README.md` automatically from `data/*.yaml`.

1. Choose the right data file under `data/`:
   - `data/surveys.yaml` — Surveys & Perspectives
   - `data/models.yaml` — Human-Like Foundation Models & Agent Modeling (`subsection`: `behavioral-foundation-models` or `training-and-grounding`)
   - `data/platforms.yaml` — Multi-Agent Simulation Platforms & Engines (`subsection`: `large-scale-engines` or `interactive-sandboxes`; requires `scale` and `environment`)
   - `data/social_science.yaml` — Social Science Domains (`subsection`: `sociology`, `economics`, `psychology`, `politics`, or `org-edu-clinical`)
   - `data/benchmarks.yaml` — Evaluation & Benchmarks (`subsection`: `individual-realism`, `population-alignment`, `social-cognition-games`, or `collective-dynamics`)
   - `data/findings.yaml` — Reliability, Biases & Failure Modes (`subsection`: `alignment-tax-sim2real`, `collapse-and-bias`, or `robustness-and-validity`)

2. Append an entry following this schema:

```yaml
- id: short-unique-slug-2026
  title: "Exact Paper or Project Title"
  authors: "First Author, Second Author et al. (Affiliation)"
  venue: "ICLR'26"          # e.g. Nature'26, ACL'25, Open-Source, arXiv
  year: 2026
  date: "2026-06"           # YYYY-MM (used for reverse-chronological sorting)
  subsection: "individual-realism" # Required for sections with subsections
  takeaway: "One crisp sentence summarizing the method/platform and its verified empirical contribution."
  domains: ["General"]      # Allowed: Sociology, Economics, Psychology, Politics, Org & Edu, Clinical, General
  tags: ["Benchmark", "User Simulation"]
  paper: "https://arxiv.org/abs/xxxx.xxxxx"    # optional for Open-Source platforms if code/project is set
  code: "https://github.com/org/repo"          # optional
  model: "https://huggingface.co/org/model"    # optional
  data: "https://huggingface.co/datasets/..."  # optional
  project: "https://project.website/"          # optional
  github_repo: "org/repo"                      # optional (adds live GitHub stars badge)
```

3. Validate and regenerate `README.md`:

```bash
pip install -r requirements.txt
python3 scripts/validate.py
python3 scripts/build_readme.py
```

4. Commit both `data/*.yaml` and the regenerated `README.md`, then open a Pull Request!
