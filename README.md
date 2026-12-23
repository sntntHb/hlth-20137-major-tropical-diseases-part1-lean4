# HLTH-20137: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20137: Grand Challenges in Major Tropical Diseases, Syndemic Mortality, and Community Screening

[![Verify Lean 4](https://github.com/sntntHb/hlth-20137-major-tropical-diseases-part1-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20137-major-tropical-diseases-part1-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25513842.svg)](https://doi.org/10.5281/zenodo.25513842)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20137** (Beatriz Barreto-Duarte, Mariana Araújo-Pereira, João P. Miguez-Pinto, Isabella B. B. Ferreira, Rodrigo C. Menezes, Gabriela L. Rosier, Caian L. Vinhaes, Mateus Maggitti-Bezerril, Klauss Villalva-Serra, and Bruno B. Andrade, *"Grand challenges in major tropical diseases"*, *Frontiers in Tropical Diseases*, 2022, `doi:10.3389/fitd.2022.1037913`).

## Verification
```bash
lean -o MajorTropicalDiseasesPart1Resolution.olean MajorTropicalDiseasesPart1Resolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25513842`](https://doi.org/10.5281/zenodo.25513842)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25513841`](https://doi.org/10.5281/zenodo.25513841)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
