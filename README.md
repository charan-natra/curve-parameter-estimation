# Curve Parameter Estimation

## Problem Statement

The aim of this assignment is to find the unknown parameters θ, M and X from the given parametric equations using the points provided in `xy_data.csv`.

The equations are:

x(t) = t cos(θ) - exp(M|t|) sin(0.3t) sin(θ) + X

y(t) = 42 + t sin(θ) + exp(M|t|) sin(0.3t) cos(θ)

where,

- 0° < θ < 50°
- -0.05 < M < 0.05
- 0 < X < 100
- 6 ≤ t ≤ 60

---

## Method Used

- First, I loaded the dataset using Pandas.
- After checking the data, I noticed that the points were not ordered, so I sorted them based on their x values.
- Then I plotted the points to understand the shape of the curve.
- I implemented the given equations in Python.
- To compare the actual and predicted points, I used L1 distance as the error measure.
- Finally, I used SciPy's Differential Evolution algorithm to find the values of θ, M and X that give the minimum error.

---

## Error Function

The error was calculated using:

```text
Error = mean(|x_actual - x_predicted| + |y_actual - y_predicted|)
```

The optimization was performed within the given parameter ranges.

---

## Estimated Values

| Parameter | Value |
|-----------|-------|
| θ | 30.043352° |
| M | 0.029987 |
| X | 55.013142 |

Final Error: **0.302318**

---

## Final Equation

### LaTeX Format

```latex
\left(
t\cos(0.524355)-e^{0.029987|t|}\sin(0.3t)\sin(0.524355)+55.013142,
42+t\sin(0.524355)+e^{0.029987|t|}\sin(0.3t)\cos(0.524355)
\right)
```

### Desmos Format

```text
(t*cos(0.524355)-exp(0.029987*abs(t))*sin(0.3*t)*sin(0.524355)+55.013142,42+t*sin(0.524355)+exp(0.029987*abs(t))*sin(0.3*t)*cos(0.524355)){6<=t<=60}
```

---

## Result

The graph below shows the comparison between the actual data points and the curve generated using the estimated parameters.

![Curve Fitting Result](curve_fit_result.png)

The predicted curve closely matches the actual data points, which indicates that the estimated parameter values are accurate.

---

## Libraries Used

- NumPy
- Pandas
- Matplotlib
- SciPy