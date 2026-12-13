# Cheat Sheet: Functions Syntax
**Module:** DAT7417 | **Week 2, Day 2**

Every example was run in Python 3.12.

---

## 1. Syntax, every part named

```text
def add_vat(price, vat_rate):      <- def + name + (parameters) + colon
    total = price * (1 + vat_rate) <- body: 4 spaces in
    return total                   <- return: hand the value back

result = add_vat(50, 0.20)         <- call: name + (arguments)
```

- **`def`**: starts a function
- **name**: lowercase words with underscores, like `add_vat`
- **parameters**: names in the brackets that wait for values
- **colon**: `:` means the indented lines belong to the function
- **body**: the indented lines that run on each call
- **`return`**: sends a value back and ends the function
- **arguments**: the values you pass in at the call

---

## 2. Variations, simple to advanced

### No parameters
**Use this when:** the job needs no input.
```python
def say_ready():
    print("Ready")


say_ready()
```
```text
Ready
```

### One parameter, with return
**Use this when:** the function works something out for the caller.
```python
def double(number):
    return number * 2


print(double(4))
```
```text
8
```

### Several parameters
**Use this when:** the answer needs more than one input. Arguments match parameters by position.
```python
def area(width, height):
    return width * height


print(area(3, 4))
```
```text
12
```

### A default argument
**Use this when:** one value is usually the same. Parameters with defaults come **last**.
```python
def shipping(weight_kg, rate=2.50):
    return weight_kg * rate


print(shipping(4))
print(shipping(4, 3.0))
```
```text
10.0
12.0
```

### Keyword arguments
**Use this when:** you want the call to say what each value means.
```python
print(shipping(rate=1.0, weight_kg=4))
```
```text
4.0
```

### Return two values as a pair
**Use this when:** a function produces two answers. The pair is called a **tuple**; Week 3 covers tuples fully.
```python
def pair():
    return 1250.5, 50.0


profit, margin = pair()
print(profit, margin)
```
```text
1250.5 50.0
```

### One function calling another
**Use this when:** a job has steps. Each step gets its own function.
```python
print(classify_bmi(calculate_bmi(72, 1.75)))
```
```text
Healthy
```
(with `calculate_bmi` and `classify_bmi` from the BMI walkthrough)

---

## 3. Common traps

- **`print` instead of `return`**: the function hands back `None`. Error: `TypeError: ... 'NoneType' ...`
- **Name used outside its function**: `NameError: name 'total' is not defined`
- **Wrong number of arguments**: `TypeError: greet() takes 1 positional argument but 2 were given`
- **Parameter with a default before one without**: `SyntaxError: parameter without a default follows parameter with a default`
- **Changing a global inside a function**: `UnboundLocalError: cannot access local variable 'count' where it is not associated with a value`
- **Missing brackets on a call**: `greet` without `( )` shows the function itself and does not run it
