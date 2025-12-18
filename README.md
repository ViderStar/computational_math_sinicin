## Computational Mathematics (Sinitsyn, Navrotskiy)

Source: `../Sinicin_Algoritmi-1.pdf` (variant 4 for all topics).

### Setup

```bash
cd /Users/artyo/PycharmProjects/computational_math_sinicin
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Extract text from PDF

```bash
source .venv/bin/activate
python scripts/extract_pdf_text.py --pdf ../Sinicin_Algoritmi-1.pdf --out data/sinicin_algoritmi_1.txt
```

### Extract pages (tables) from PDF (macOS)

Uses `qlmanage` to render a one-page PDF into `*.pdf.png`.

```bash
source .venv/bin/activate
python scripts/extract_pdf_pages.py --pdf ../Sinicin_Algoritmi-1.pdf --pages 47,55,65,79
```

### Topics

- `theme_01_math_models_and_numerical_methods/`
- `theme_02_slae/`
- `theme_03_function_approximation/`
- `theme_04_derivatives_and_integrals/`
- `theme_05_nonlinear_equations/`
- `theme_06_function_minimization/`
- `theme_07_ode_cauchy_problem/`

