import math

def math_utils(number):
    """math (вбудована): корінь, факторіал і гіпотенуза."""
    return {
        "sqrt": math.sqrt(number),
        "factorial": math.factorial(int(number)),
        "hypot_3_4": math.hypot(3, 4),
    }
