# Alpha_Level_Set_of_Fuzzy_Set_in_Python

This program demonstrates how Python can be used to compute the **Alpha-Level (α-cut) Set of a Fuzzy Set** using a structured, step-by-step approach.

The code follows a simple procedural style, making it easy to understand and suitable for academic purposes.

---

## What This Program Teaches

- What an alpha-level (α-cut) set is  
- How fuzzy membership values are used in decision making  
- How to translate mathematical logic into Python code  
- How to write clean and readable structured programs  

---

## Concept

The **Alpha-Level Set (α-cut)** is defined as:

> All elements whose membership value is **greater than or equal to α**

Mathematically:

α-cut = { x | μ(x) ≥ α }

---

## Code

```python
# ---------------------------------------------------------
# Program: Alpha-Level Set of a Fuzzy Set
# ---------------------------------------------------------
# This program:
# 1. Defines a fuzzy set
# 2. Takes alpha value from user
# 3. Computes alpha-level set
# ---------------------------------------------------------


# ---------------- STEP 1: DEFINING SET ----------------
# Creating universe of discourse
patientSet = {"A", "B", "C", "D", "E"}


# ---------------- STEP 2: DEFINING FUZZY SET ----------------
# Creating fuzzy set with membership values
fuzzySet = {
    "A": 0.0,
    "B": 0.4,
    "C": 0.6,
    "D": 0.8,
    "E": 1.0
}


# ---------------- STEP 3: INPUT ----------------
# Taking alpha value from user
alphaValue = float(input("Enter the value of alpha (0 to 1): "))


# ---------------- STEP 4: PROCESS ----------------
# Creating list to store alpha-level elements
alphaSet = []

# Looping through fuzzy set
for element in fuzzySet:
    # Getting membership value
    muValue = fuzzySet[element]

    # Checking condition μ(x) ≥ α
    if muValue >= alphaValue:
        # Adding element to alpha-level set
        alphaSet.append(element)


# ---------------- STEP 5: OUTPUT ----------------

# Displaying fuzzy set
print("\nFuzzy Set:")
for element in fuzzySet:
    print(element, "->", fuzzySet[element])

# Displaying alpha value
print("\nAlpha Value:", alphaValue)

# Displaying alpha-level set
print("\nAlpha-Level Set:", alphaSet)
```

---

## Example Output

```bash
Enter the value of alpha (0 to 1): 0.5

Fuzzy Set:
A -> 0.0
B -> 0.4
C -> 0.6
D -> 0.8
E -> 1.0

Alpha Value: 0.5

Alpha-Level Set: ['C', 'D', 'E']
```

---

## Code Features

- Step-by-step structured flow  
- Clear and readable logic  
- Use of meaningful variable names (camelCase)  
- Inline comments for explanation  
- Beginner-friendly implementation  

---

## Skills Highlighted

- Fuzzy Logic Fundamentals  
- Python Programming  
- Mathematical Problem Solving  
- Clean Code Practices  

---

## Conclusion

This program demonstrates how the **alpha-level set** of a fuzzy set can be computed using Python in a simple and structured way. It builds a strong foundation for understanding advanced fuzzy logic applications.

---

## Author

Sourojit Sarkar  
Python Developer |