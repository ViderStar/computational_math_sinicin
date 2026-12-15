![Computational Mathematics · BSUIR. Bar chart of successive over-relaxation: iteration count for the relaxation parameter ω from 0.2 to 2.0, minimum 14 at ω = 1.4, no convergence at ω = 2.0.](.github/assets/cover.en.svg)

**English** · [Русский](README.ru.md) · [Беларуская](README.be.md)

<p align="center">
  <a href="#topics">Topics</a>　·　
  <a href="helpers/">Numerical methods</a>　·　
  <a href="#setup">Setup</a>　·　
  <a href="#pdf-helpers">PDF helpers</a>
</p>

Lab work of the BSUIR master's course **Computational Mathematics (Sinitsyn, Navrotskiy)**. Source: `../Sinicin_Algoritmi-1.pdf` (it lies one level above the repository and is not stored in it). Variant 4 for all topics.

Each topic folder holds the control questions with answers (`theme_NN_*.md`, in Russian) and, from topic 02 on, a script `run_variant_04.py` that solves the variant 4 task and writes tables and plots to `out/`. The methods themselves live in [`helpers/`](helpers/): Gauss, Thomas and Cholesky solvers, Jacobi and Seidel/SOR iterations, polynomial interpolation, difference derivatives and quadratures, Wegstein and Newton root finders, quadratic-parabola and golden-section minimisers, second-order Runge–Kutta.

## Topics

| № | Topic | Variant 4 task | Result | Files |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Mathematical models and numerical methods | Control questions only | — | [notes](theme_01_math_models_and_numerical_methods/theme_01_math_models_and_numerical_methods.md) |
| 02 | [Linear systems (SLAE)](theme_02_slae/) | Method `MZ`, solved by Seidel with relaxation (SOR); 5×5 system with q = −2.57, d = 2, ε = 10⁻⁴; iterations against ω ∈ [0.2, 2], step 0.2 | Best ω = **1.4**, **14** iterations; at ω = 2.0 no convergence | [notes](theme_02_slae/theme_02_slae.md) · [code](theme_02_slae/run_variant_04.py) · [out](theme_02_slae/out/) |
| 03 | [Function approximation](theme_03_function_approximation/) | f(x) = eˣ/x³ − sin³x on [4, 7], m = 4 nodes, degree 3, general form (`POG`, Gauss solver) | Max error **0.3046** on 21 points | [notes](theme_03_function_approximation/theme_03_function_approximation.md) · [code](theme_03_function_approximation/run_variant_04.py) · [out](theme_03_function_approximation/out/) |
| 04 | [Derivatives and integrals](theme_04_derivatives_and_integrals/) | The same f on [4, 7], automatic step choice (`Автомат`), reference value 6.118 | ε = 0.001 gives 6.11852582 on 16 intervals; derivative error falls as h (end points) and h² (inner points) | [notes](theme_04_derivatives_and_integrals/theme_04_derivatives_and_integrals.md) · [code](theme_04_derivatives_and_integrals/run_variant_04.py) · [out](theme_04_derivatives_and_integrals/out/) |
| 05 | [Nonlinear equations](theme_05_nonlinear_equations/) | f(x) = eˣ/x³ − sin³x − 2 on [4, 7], Wegstein method (`MV`), ε = 10⁻⁴ | Three roots: 4.595297, 5.160559, 6.132001 in 5, 6 and 5 iterations | [notes](theme_05_nonlinear_equations/theme_05_nonlinear_equations.md) · [code](theme_05_nonlinear_equations/run_variant_04.py) · [out](theme_05_nonlinear_equations/out/) |
| 06 | [Function minimisation](theme_06_function_minimization/) | f(x) = eˣ/x³ − 30 cos x on [0.2, 12], quadratic parabola (`MP2`) | Minimum at x ≈ 6.2465; 2 to 5 iterations for ε from 10⁻² to 10⁻⁵ | [notes](theme_06_function_minimization/theme_06_function_minimization.md) · [code](theme_06_function_minimization/run_variant_04.py) · [out](theme_06_function_minimization/out/) |
| 07 | [Cauchy problem for ODEs](theme_07_ode_cauchy_problem/) | System u₁′ = u₁eˣ/(x·u₂), u₂′ = 2u₁ + u₂ − 4x on [1, 4], u₁(1) = 2, u₂(1) = e; exact solution u₁ = 2x, u₂ = eˣ; second-order Runge–Kutta (`M4`) | Error below 10⁻⁴ at h ≈ 0.0047 (u₁ 6.5·10⁻⁵, u₂ 2.1·10⁻⁵) | [notes](theme_07_ode_cauchy_problem/theme_07_ode_cauchy_problem.md) · [code](theme_07_ode_cauchy_problem/run_variant_04.py) · [out](theme_07_ode_cauchy_problem/out/) |

The numbers in the *Result* column come from running the scripts; the notes files hold the same task data and the control questions.

## Setup

```bash
cd computational_math_sinicin
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`requirements.txt` lists only `pypdf` and `cryptography`. The scripts draw plots when `matplotlib` is installed and skip them otherwise.

Run a topic from the repository root, for example the SLAE one:

```bash
./.venv/bin/python theme_02_slae/run_variant_04.py
```

It prints the best ω, the iteration count and the solution, and writes `theme_02_slae/out/iters_vs_omega.csv` (the data behind the cover chart).

## PDF helpers

Extract the text from the PDF:

```bash
source .venv/bin/activate
python scripts/extract_pdf_text.py --pdf ../Sinicin_Algoritmi-1.pdf --out data/sinicin_algoritmi_1.txt
```

Extract pages (tables) from the PDF (macOS). The script uses `qlmanage` to render a one-page PDF into `*.pdf.png`:

```bash
source .venv/bin/activate
python scripts/extract_pdf_pages.py --pdf ../Sinicin_Algoritmi-1.pdf --pages 47,55,65,79
```
