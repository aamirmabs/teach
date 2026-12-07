# Self-Study Pack: NumPy Next Steps
**Module:** DAT7417 | **Released:** Week 4, Day 2 | **Time:** about 40 minutes | **Tool:** Google Colab

In class you saw vectorised arithmetic. This pack adds boolean masks, `np.where`, missing values and simple statistics. Paste each code block into a Colab cell and run it.

---

## 1. Boolean masks
**Analogy:** a mask is a stencil laid over a column of numbers. Only the cells where the test is true show through.
```python
import numpy as np

prices = np.array([12.5, 40.0, 7.25, 99.99, 20.0])
mask = prices > 20
print(mask)
print(prices[mask])
print(mask.sum())
```
`mask.sum()` counts the `True` values.

## 2. np.where: label every value
```python
labels = np.where(prices > 20, 'High', 'Low')
print(labels)
```

## 3. Missing values
```python
scores = np.array([70.0, np.nan, 85.0, 90.0])
print(scores.mean())
print(np.nanmean(scores))
print(np.isnan(scores).sum())
```
One `nan` makes the ordinary mean `nan`. Use `np.nanmean` or filter first. `np.nan` is not zero.

## 4. Simple statistics
```python
data = np.array([4, 8, 15, 16, 23, 42])
print(data.min(), data.max(), data.mean(), np.median(data), data.std())
print(np.percentile(data, [25, 75]))
```

---

## Practice Tasks
1. Create an array of five temperatures in Celsius and convert all to Fahrenheit in one line.
2. From `[3, 18, 7, 25, 11]`, show only values above 10.
3. Count how many values in that array are below 10.
4. Label each value `'Pass'` if at least 12, otherwise `'Fail'`.
5. Compute the mean of `[5.0, np.nan, 7.0, 9.0]` ignoring the missing value.
6. Replace every `nan` in `[5.0, np.nan, 7.0]` with the mean of the other values.
7. Find the 75th percentile of `[2, 4, 6, 8, 10, 12]`.
8. Explain in one sentence why `fillna(0)` or replacing `nan` with 0 can bias an average.

## Answers
```python
# 1
temps_c = np.array([0, 10, 20, 30, 40]); temps_f = temps_c * 9 / 5 + 32
# 2
a = np.array([3, 18, 7, 25, 11]); a[a > 10]
# 3
(a < 10).sum()
# 4
np.where(a >= 12, 'Pass', 'Fail')
# 5
np.nanmean(np.array([5.0, np.nan, 7.0, 9.0]))
# 6
x = np.array([5.0, np.nan, 7.0]); x[np.isnan(x)] = np.nanmean(x)
# 7
np.percentile([2, 4, 6, 8, 10, 12], 75)
```
Answer 8: zero is a real value, so it pulls the average down and hides the fact that data was missing.

**Common drawbacks:** confusing `and` with `&` in masks (use `&` and `|` with brackets); arrays holding one type only; forgetting that `nan == nan` is false (use `np.isnan`).
