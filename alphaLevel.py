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
patientSet: set[str] = {"A", "B", "C", "D", "E"}


# ---------------- STEP 2: DEFINING FUZZY SET ----------------
# Creating fuzzy set with membership values
fuzzySet: dict[str, float] = {
    "A": 0.0,
    "B": 0.4,
    "C": 0.6,
    "D": 0.8,
    "E": 1.0
}


# ---------------- STEP 3: INPUT ----------------
# Taking alpha value from user
alphaValue: float = float(input("Enter the value of alpha (0 to 1): "))


# ---------------- STEP 4: PROCESS ----------------
# Creating list to store alpha-level elements
alphaSet: list[str] = []

# Looping through fuzzy set
for element in fuzzySet:
    # Getting membership value
    muValue: float = fuzzySet[element]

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