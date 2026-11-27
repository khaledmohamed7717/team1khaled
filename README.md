# Bisection Method – Numerical Analysis

**Team:** Team 1  
**Topic:** Bisection Method (Root Finding)  
**Language:** Python

## 1. Introduction
The Bisection Method is a numerical technique used to approximate a root of a continuous function `f(x)` on an interval `[a, b]`.

## 2. Condition
The method requires:
- `f(x)` to be continuous on `[a, b]`.
- `f(a) * f(b) < 0` (the function has opposite signs at the endpoints).

## 3. Algorithm
1. Choose the initial interval `[a, b]`.
2. Calculate the midpoint: `c = (a + b) / 2`.
3. Evaluate `f(c)`.
4. If `f(c) = 0` or the interval is sufficiently small, stop.
5. If `f(a) * f(c) < 0`, set `b = c`; otherwise set `a = c`.
6. Repeat until the stopping condition is satisfied.

## 4. Error bound
After `n` iterations, the interval-based error bound is:
`(b - a) / 2^(n+1)` when the original interval width is `b-a`.

## 5. Example
Solve `x^3 - x - 2 = 0` on `[1, 2]` with tolerance `0.000001`.

Expected approximate root: about `1.5213797`.

## 6. How to run
1. Install Python 3.
2. Open a terminal in this folder.
3. Run: `python bisection.py`
4. Enter a function, interval, and tolerance when prompted.

Supported expression examples:
- `x**3 - x - 2`
- `x**2 - 4`
- `cos(x) - x`
- `exp(x) - 3`

Supported functions include `sin`, `cos`, `tan`, `exp`, `log`, `sqrt`, `abs`, `pi`, and `e`.

## 7. Files
- `bisection.py`: implementation and interactive program.
- `README.md`: project explanation and instructions.
- `team_data.csv`: Team 1 details for the class tracking sheet.

## 8. Team Members
1. عمرو أشرف محسن
2. خالد محمد عبدالفتاح
3. يوسف مصطفى إسماعيل
4. أمير خالد جنيدي
5. محمد منذر عاشور
6. عادل عاطف
7. ذياد أشرف ممدوح
8. عبدالرحمن إيهاب أبوالجلاجل
9. مؤمن مجدي
10. مجدي أحمد عبدالعاطي
