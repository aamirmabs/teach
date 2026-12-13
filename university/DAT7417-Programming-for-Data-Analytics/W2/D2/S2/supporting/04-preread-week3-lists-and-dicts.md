# Pre-Read: Lists and Dicts (Bridge to Week 3)
**Module:** DAT7417 | **Reading Time:** 5 minutes | **Before:** Week 3, Day 1

## A List: Many Values in Order

```python
patients = ["Asha", "Ben", "Chen"]
print(patients[0])
print(len(patients))
```

```text
Asha
3
```

- Square brackets `[ ]` make a **list**
- `patients[0]` is the first item, because counting starts at 0
- `len(patients)` counts the items

## A Dict: Values Found by a Label

```python
clinic = {"name": "Northside Health", "patients_seen": 18}
print(clinic["name"])
print(clinic["patients_seen"])
```

```text
Northside Health
18
```

- Curly brackets `{ }` make a **dict**
- Each entry is `label: value`. The label is called a **key**
- You look a value up by its key, not by its position

## Quick Check Before Week 3

1. What is `patients[1]`?
2. What does `len(patients)` give if you add a fourth name?
3. What do you write to get `18` from `clinic`?

*(Answers: `"Ben"`; `4`; `clinic["patients_seen"]`.)*
