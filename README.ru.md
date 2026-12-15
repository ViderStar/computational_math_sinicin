![Вычислительная математика · БГУИР. Столбчатая диаграмма метода последовательной верхней релаксации: число итераций при параметре ω от 0,2 до 2,0, минимум 14 при ω = 1,4, при ω = 2,0 сходимости нет.](.github/assets/cover.ru.svg)

[English](README.md) · **Русский** · [Беларуская](README.be.md)

<p align="center">
  <a href="#темы">Темы</a>　·　
  <a href="helpers/">Численные методы</a>　·　
  <a href="#подготовка">Подготовка</a>　·　
  <a href="#работа-с-pdf">Работа с PDF</a>
</p>

Лабораторные работы магистратуры БГУИР по дисциплине **«Вычислительная математика» (Синицын, Навроцкий)**. Источник: `../Sinicin_Algoritmi-1.pdf` (файл лежит на уровень выше репозитория и в нём не хранится). Вариант 4 для всех тем.

В папке каждой темы — контрольные вопросы с ответами (`theme_NN_*.md`), а начиная с темы 02 ещё и скрипт `run_variant_04.py`: он решает задачу варианта 4 и пишет таблицы и графики в `out/`. Сами методы собраны в [`helpers/`](helpers/): решатели Гаусса, прогонки и Холецкого, итерации Якоби и Зейделя с релаксацией, интерполяционные многочлены, разностные производные и квадратуры, поиск корней методами Вегстейна и Ньютона, минимизация квадратичной параболой и золотым сечением, метод Рунге–Кутты второго порядка.

## Темы

| № | Тема | Задача варианта 4 | Результат | Файлы |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Математические модели и численные методы | Только контрольные вопросы | — | [ответы](theme_01_math_models_and_numerical_methods/theme_01_math_models_and_numerical_methods.md) |
| 02 | [Системы линейных уравнений (СЛАУ)](theme_02_slae/) | Метод `MZ`, решение методом Зейделя с релаксацией (SOR); система 5×5 при q = −2,57, d = 2, ε = 10⁻⁴; число итераций в зависимости от ω ∈ [0,2; 2], шаг 0,2 | Лучшее ω = **1,4**, **14** итераций; при ω = 2,0 сходимости нет | [ответы](theme_02_slae/theme_02_slae.md) · [код](theme_02_slae/run_variant_04.py) · [out](theme_02_slae/out/) |
| 03 | [Аппроксимация функций](theme_03_function_approximation/) | f(x) = eˣ/x³ − sin³x на [4, 7], m = 4 узла, степень 3, общий вид (`POG`, решение методом Гаусса) | Максимальная погрешность **0,3046** на 21 точке | [ответы](theme_03_function_approximation/theme_03_function_approximation.md) · [код](theme_03_function_approximation/run_variant_04.py) · [out](theme_03_function_approximation/out/) |
| 04 | [Производные и интегралы](theme_04_derivatives_and_integrals/) | Та же f на [4, 7], автоматический выбор шага (`Автомат`), эталонное значение 6,118 | При ε = 0,001 получено 6,11852582 на 16 интервалах; погрешность производных убывает как h (крайние точки) и h² (внутренние) | [ответы](theme_04_derivatives_and_integrals/theme_04_derivatives_and_integrals.md) · [код](theme_04_derivatives_and_integrals/run_variant_04.py) · [out](theme_04_derivatives_and_integrals/out/) |
| 05 | [Нелинейные уравнения](theme_05_nonlinear_equations/) | f(x) = eˣ/x³ − sin³x − 2 на [4, 7], метод Вегстейна (`MV`), ε = 10⁻⁴ | Три корня: 4,595297; 5,160559; 6,132001 за 5, 6 и 5 итераций | [ответы](theme_05_nonlinear_equations/theme_05_nonlinear_equations.md) · [код](theme_05_nonlinear_equations/run_variant_04.py) · [out](theme_05_nonlinear_equations/out/) |
| 06 | [Минимизация функций](theme_06_function_minimization/) | f(x) = eˣ/x³ − 30 cos x на [0,2; 12], квадратичная парабола (`MP2`) | Минимум в точке x ≈ 6,2465; от 2 до 5 итераций при ε от 10⁻² до 10⁻⁵ | [ответы](theme_06_function_minimization/theme_06_function_minimization.md) · [код](theme_06_function_minimization/run_variant_04.py) · [out](theme_06_function_minimization/out/) |
| 07 | [Задача Коши для ОДУ](theme_07_ode_cauchy_problem/) | Система u₁′ = u₁eˣ/(x·u₂), u₂′ = 2u₁ + u₂ − 4x на [1, 4], u₁(1) = 2, u₂(1) = e; точное решение u₁ = 2x, u₂ = eˣ; метод Рунге–Кутты второго порядка (`M4`) | Погрешность меньше 10⁻⁴ при h ≈ 0,0047 (u₁ — 6,5·10⁻⁵, u₂ — 2,1·10⁻⁵) | [ответы](theme_07_ode_cauchy_problem/theme_07_ode_cauchy_problem.md) · [код](theme_07_ode_cauchy_problem/run_variant_04.py) · [out](theme_07_ode_cauchy_problem/out/) |

Числа в столбце «Результат» получены запуском скриптов; в файлах с ответами — те же данные задач и контрольные вопросы.

## Подготовка

```bash
cd computational_math_sinicin
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

В `requirements.txt` только `pypdf` и `cryptography`. Графики скрипты строят, если установлен `matplotlib`, иначе пропускают.

Тема запускается из корня репозитория, например СЛАУ:

```bash
./.venv/bin/python theme_02_slae/run_variant_04.py
```

Скрипт печатает лучшее ω, число итераций и решение и пишет `theme_02_slae/out/iters_vs_omega.csv` (данные для диаграммы на обложке).

## Работа с PDF

Извлечь текст из PDF:

```bash
source .venv/bin/activate
python scripts/extract_pdf_text.py --pdf ../Sinicin_Algoritmi-1.pdf --out data/sinicin_algoritmi_1.txt
```

Извлечь страницы (таблицы) из PDF (macOS). Скрипт использует `qlmanage`, чтобы превратить одностраничный PDF в `*.pdf.png`:

```bash
source .venv/bin/activate
python scripts/extract_pdf_pages.py --pdf ../Sinicin_Algoritmi-1.pdf --pages 47,55,65,79
```
