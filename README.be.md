![Вылічальная матэматыка · БДУІР. Слупковая дыяграма метаду паслядоўнай верхняй рэлаксацыі: колькасць ітэрацый пры параметры ω ад 0,2 да 2,0, мінімум 14 пры ω = 1,4, пры ω = 2,0 збежнасці няма.](.github/assets/cover.be.svg)

[English](README.md) · [Русский](README.ru.md) · **Беларуская**

<p align="center">
  <a href="#тэмы">Тэмы</a>　·　
  <a href="helpers/">Лікавыя метады</a>　·　
  <a href="#падрыхтоўка">Падрыхтоўка</a>　·　
  <a href="#праца-з-pdf">Праца з PDF</a>
</p>

Лабараторныя работы магістратуры БДУІР па дысцыпліне **«Вылічальная матэматыка» (Сініцын, Навроцкі)**. Крыніца: `../Sinicin_Algoritmi-1.pdf` (файл ляжыць на ўзровень вышэй за рэпазіторый і ў ім не захоўваецца). Варыянт 4 для ўсіх тэм.

У тэчцы кожнай тэмы — кантрольныя пытанні з адказамі (`theme_NN_*.md`), а пачынаючы з тэмы 02 яшчэ і скрыпт `run_variant_04.py`: ён рашае задачу варыянта 4 і піша табліцы і графікі ў `out/`. Самі метады сабраны ў [`helpers/`](helpers/): рашальнікі Гаўса, прагонкі і Халецкага, ітэрацыі Якобі і Зейдэля з рэлаксацыяй, інтэрпаляцыйныя шматчлены, разнасныя вытворныя і квадратуры, пошук каранёў метадамі Вегстэйна і Ньютана, мінімізацыя квадратычнай парабалай і залатым сячэннем, метад Рунге–Куты другога парадку.

## Тэмы

| № | Тэма | Задача варыянта 4 | Вынік | Файлы |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Матэматычныя мадэлі і лікавыя метады | Толькі кантрольныя пытанні | — | [адказы](theme_01_math_models_and_numerical_methods/theme_01_math_models_and_numerical_methods.md) |
| 02 | [Сістэмы лінейных ураўненняў (СЛАУ)](theme_02_slae/) | Метад `MZ`, рашэнне метадам Зейдэля з рэлаксацыяй (SOR); сістэма 5×5 пры q = −2,57, d = 2, ε = 10⁻⁴; колькасць ітэрацый у залежнасці ад ω ∈ [0,2; 2], крок 0,2 | Найлепшае ω = **1,4**, **14** ітэрацый; пры ω = 2,0 збежнасці няма | [адказы](theme_02_slae/theme_02_slae.md) · [код](theme_02_slae/run_variant_04.py) · [out](theme_02_slae/out/) |
| 03 | [Апраксімацыя функцый](theme_03_function_approximation/) | f(x) = eˣ/x³ − sin³x на [4, 7], m = 4 вузлы, ступень 3, агульны выгляд (`POG`, рашэнне метадам Гаўса) | Максімальная хібнасць **0,3046** у 21 пункце | [адказы](theme_03_function_approximation/theme_03_function_approximation.md) · [код](theme_03_function_approximation/run_variant_04.py) · [out](theme_03_function_approximation/out/) |
| 04 | [Вытворныя і інтэгралы](theme_04_derivatives_and_integrals/) | Тая ж f на [4, 7], аўтаматычны выбар кроку (`Автомат`), эталоннае значэнне 6,118 | Пры ε = 0,001 атрымана 6,11852582 на 16 інтэрвалах; хібнасць вытворных змяншаецца як h (крайнія пункты) і h² (унутраныя) | [адказы](theme_04_derivatives_and_integrals/theme_04_derivatives_and_integrals.md) · [код](theme_04_derivatives_and_integrals/run_variant_04.py) · [out](theme_04_derivatives_and_integrals/out/) |
| 05 | [Нелінейныя ўраўненні](theme_05_nonlinear_equations/) | f(x) = eˣ/x³ − sin³x − 2 на [4, 7], метад Вегстэйна (`MV`), ε = 10⁻⁴ | Тры карані: 4,595297; 5,160559; 6,132001 за 5, 6 і 5 ітэрацый | [адказы](theme_05_nonlinear_equations/theme_05_nonlinear_equations.md) · [код](theme_05_nonlinear_equations/run_variant_04.py) · [out](theme_05_nonlinear_equations/out/) |
| 06 | [Мінімізацыя функцый](theme_06_function_minimization/) | f(x) = eˣ/x³ − 30 cos x на [0,2; 12], квадратычная парабала (`MP2`) | Мінімум у пункце x ≈ 6,2465; ад 2 да 5 ітэрацый пры ε ад 10⁻² да 10⁻⁵ | [адказы](theme_06_function_minimization/theme_06_function_minimization.md) · [код](theme_06_function_minimization/run_variant_04.py) · [out](theme_06_function_minimization/out/) |
| 07 | [Задача Кашы для ЗДУ](theme_07_ode_cauchy_problem/) | Сістэма u₁′ = u₁eˣ/(x·u₂), u₂′ = 2u₁ + u₂ − 4x на [1, 4], u₁(1) = 2, u₂(1) = e; дакладнае рашэнне u₁ = 2x, u₂ = eˣ; метад Рунге–Куты другога парадку (`M4`) | Хібнасць меншая за 10⁻⁴ пры h ≈ 0,0047 (u₁ — 6,5·10⁻⁵, u₂ — 2,1·10⁻⁵) | [адказы](theme_07_ode_cauchy_problem/theme_07_ode_cauchy_problem.md) · [код](theme_07_ode_cauchy_problem/run_variant_04.py) · [out](theme_07_ode_cauchy_problem/out/) |

ЗДУ — звычайныя дыферэнцыяльныя ўраўненні. Лікі ў слупку «Вынік» атрыманы запускам скрыптоў; у файлах з адказамі — тыя ж даныя задач і кантрольныя пытанні.

## Падрыхтоўка

```bash
cd computational_math_sinicin
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

У `requirements.txt` толькі `pypdf` і `cryptography`. Графікі скрыпты будуюць, калі ўсталяваны `matplotlib`, інакш прапускаюць.

Тэма запускаецца з кораня рэпазіторыя, напрыклад СЛАУ:

```bash
./.venv/bin/python theme_02_slae/run_variant_04.py
```

Скрыпт друкуе найлепшае ω, колькасць ітэрацый і рашэнне і піша `theme_02_slae/out/iters_vs_omega.csv` (даныя для дыяграмы на вокладцы).

## Праца з PDF

Выняць тэкст з PDF:

```bash
source .venv/bin/activate
python scripts/extract_pdf_text.py --pdf ../Sinicin_Algoritmi-1.pdf --out data/sinicin_algoritmi_1.txt
```

Выняць старонкі (табліцы) з PDF (macOS). Скрыпт выкарыстоўвае `qlmanage`, каб ператварыць аднастаронкавы PDF у `*.pdf.png`:

```bash
source .venv/bin/activate
python scripts/extract_pdf_pages.py --pdf ../Sinicin_Algoritmi-1.pdf --pages 47,55,65,79
```
