# HLTH-20137: Pure Lean 4 Formal Resolution of HLTH-20137: Grand Challenges in Major Tropical Diseases, Syndemic Mortality, and Community Screening

[![Verify Lean 4](https://github.com/sntntHb/hlth-20137-major-tropical-diseases-part1-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20137-major-tropical-diseases-part1-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25513842.svg)](https://doi.org/10.5281/zenodo.25513842)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20137** (Beatriz Barreto-Duarte, Mariana Araújo-Pereira, João P. Miguez-Pinto, Isabella B. B. Ferreira, Rodrigo C. Menezes, Gabriela L. Rosier, Caian L. Vinhaes, Mateus Maggitti-Bezerril, Klauss Villalva-Serra, and Bruno B. Andrade, *"Grand challenges in major tropical diseases"*, *Frontiers in Tropical Diseases*, 2022, `doi:10.3389/fitd.2022.1037913`).

## Verification
```bash
lean -o MajorTropicalDiseasesPart1Resolution.olean MajorTropicalDiseasesPart1Resolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25513842`](https://doi.org/10.5281/zenodo.25513842)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25513841`](https://doi.org/10.5281/zenodo.25513841)
