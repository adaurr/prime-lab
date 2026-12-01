# prime-lab

[![Tests](https://github.com/adaurr/prime-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/adaurr/prime-lab/actions/workflows/tests.yml)

> Números primos dibujados como espirales, comprobados con Fermat y Miller-Rabin, y explorados con estadística.

![Espirales de primos: Ulam, Sacks y Vogel](figures/prime_spirals.png)

## Pregunta

A primera vista los primos parecen aleatorios, pero siguen regularidades profundas. Este proyecto construye las herramientas para generar y comprobar primos, y después usa la visualización y la estadística para preguntarse:

- ¿Qué estructura aparece al dibujar los primos en espirales?
- ¿Cómo de bien se ajustan a los recuentos reales aproximaciones clásicas como el teorema de los números primos?
- ¿Cómo se distinguen los primos de los compuestos que se hacen pasar por primos (números de Carmichael)?

## Datos

No hay datos externos. Todo lo genera el paquete `primelab`, así que cada resultado es totalmente reproducible.

## Método

El paquete `primelab` (en `src/primelab/`):

| Módulo | Contenido |
|---|---|
| `sieve.py` | Criba de Eratóstenes vectorizada con NumPy (unas 30 veces más rápida que Python puro para n = 10⁶) |
| `primality.py` | División por tentativa, test de Fermat y Miller-Rabin; determinista para n < 3,3·10²⁴ usando como bases los 13 primeros primos |
| `spirals.py` | Coordenadas y gráficos de las espirales de Ulam, Sacks y Vogel (ángulo áureo) |

Se prueba con `pytest`, usando `sympy.isprime` como oráculo independiente.

Notebooks:

| Notebook | Tema |
|---|---|
| [`00_math_notes`](notebooks/00_math_notes.ipynb) | Criba, aritmética modular, pequeño teorema de Fermat, números de Carmichael y Miller-Rabin, con ejemplos pequeños resueltos |
| [`01_prime_spirals`](notebooks/01_prime_spirals.ipynb) | Espirales de Ulam, Sacks y Vogel, el polinomio de Euler k² + k + 41 y el número áureo |

## Resultados

- **Los números de Carmichael engañan a Fermat, pero no a Miller-Rabin.** Para 561 = 3·11·17, las 319 bases coprimas pasan el test de Fermat. Miller-Rabin con base 2 encuentra la raíz cuadrada no trivial 67² ≡ 1 (mod 561), que demuestra que 561 es compuesto e incluso revela sus factores: mcd(66, 561) = 33 y mcd(68, 561) = 17.
- **La cota determinista es exacta.** 3 317 044 064 679 887 385 961 981 engaña a las 13 bases 2…41, y la base 43 lo desenmascara.
- **Las diagonales de Ulam son reales.** El polinomio de Euler k² + k + 41 da primos el 41,5 % de las veces para k < 10 000, 3,3 veces más de lo esperado en impares al azar del mismo tamaño.
- **El ángulo áureo ordena los primos en brazos.** En el girasol de Vogel, los brazos visibles agrupan números congruentes módulo un número de Fibonacci, así que los primos solo ocupan los brazos cuyo resto es coprimo con ese módulo.

## Cómo ejecutarlo

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -e ".[dev]"
    pytest
    jupyter lab

## Estructura del proyecto

    src/primelab/   el paquete: criba, tests de primalidad, espirales
    tests/          tests con pytest
    notebooks/      explicaciones y figuras
    figures/        imágenes exportadas
    data/           sin uso (todo se genera)

## Próximos pasos

- Contar primos: π(x) frente a x/ln x y Li(x)
- El sesgo de Chebyshev y el sesgo en el último dígito de primos consecutivos
- Números construibles: el número áureo, los primos de Fermat y el teorema de Gauss-Wantzel
- Teoría de Galois: polinomios ciclotómicos y por qué la quíntica general no es resoluble por radicales

## Autora

Ada Suárez Urruzola · [LinkedIn](https://www.linkedin.com/in/ada-suárez-urruzola-5484491b5)
