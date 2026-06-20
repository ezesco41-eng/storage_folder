# ==========================================
# FILE LOCATION: storage_folder/Panadas.py
# ==========================================

def calculate_values(a, b):
    """
    Core math evaluations based on numeric comparisons.
    """
    if a > b:
        print("Condition met: A is greater than B (A / B)")
        return a / b
    elif b > a:
        print("Condition met: B is greater than A (A^-B)")
        return a ** -b
    else:
        print("Condition met: A and B are equal (A * B)")
        return a * b