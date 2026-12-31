import math
from decimal import Decimal
from fractions import Fraction


def demonstrate_integer_type() -> None:
    print("\n--- INTEGER TYPE ---")

    positive = 100
    negative = -50
    zero = 0
    large_number = 10**30
    readable_number = 1_000_000

    print(f"Positive: {positive}")
    print(f"Negative: {negative}")
    print(f"Zero: {zero}")
    print(f"Large integer: {large_number}")
    print(f"Readable integer: {readable_number}")
    print(f"Type: {type(positive).__name__}")
    print(f"Bit length: {large_number.bit_length()}")


def demonstrate_integer_representations() -> None:
    print("\n--- INTEGER REPRESENTATIONS ---")

    decimal_value = 255
    binary_value = 0b11111111
    octal_value = 0o377
    hexadecimal_value = 0xFF

    print(f"Decimal: {decimal_value}")
    print(f"Binary literal: {binary_value}")
    print(f"Octal literal: {octal_value}")
    print(f"Hexadecimal literal: {hexadecimal_value}")

    print(f"Binary representation: {bin(decimal_value)}")
    print(f"Octal representation: {oct(decimal_value)}")
    print(f"Hex representation: {hex(decimal_value)}")


def demonstrate_float_type() -> None:
    print("\n--- FLOAT TYPE ---")

    temperature = 36.5
    negative = -12.75
    scientific_large = 1.5e3
    scientific_small = 2.5e-4

    print(f"Temperature: {temperature}")
    print(f"Negative float: {negative}")
    print(f"Scientific notation: {scientific_large}")
    print(f"Small scientific value: {scientific_small}")
    print(f"Type: {type(temperature).__name__}")


def demonstrate_arithmetic_operations() -> None:
    print("\n--- ARITHMETIC OPERATIONS ---")

    a = 17
    b = 5

    addition = a + b
    subtraction = a - b
    multiplication = a * b
    division = a / b
    floor_division = a // b
    remainder = a % b
    exponentiation = a**b

    print(f"Addition: {addition}")
    print(f"Subtraction: {subtraction}")
    print(f"Multiplication: {multiplication}")
    print(f"Division: {division}")
    print(f"Floor division: {floor_division}")
    print(f"Remainder: {remainder}")
    print(f"Exponentiation: {exponentiation}")

    quotient, remainder = divmod(a, b)

    print(f"divmod(): quotient={quotient}, remainder={remainder}")


def demonstrate_negative_floor_division() -> None:
    print("\n--- NEGATIVE FLOOR DIVISION ---")

    a = -17
    b = 5

    division = a / b
    floor_division = a // b
    remainder = a % b
    reconstructed = floor_division * b + remainder

    print(f"Division: {division}")
    print(f"Floor division: {floor_division}")
    print(f"Remainder: {remainder}")
    print(f"Reconstructed value: {reconstructed}")


def demonstrate_mixed_numeric_types() -> None:
    print("\n--- MIXED NUMERIC TYPES ---")

    integer_value = 10
    float_value = 2.5

    addition = integer_value + float_value
    multiplication = integer_value * float_value
    division = integer_value / 2
    floor_division = integer_value // 2

    print(f"Addition: {addition}, Type: {type(addition).__name__}")
    print(f"Multiplication: {multiplication}, Type: {type(multiplication).__name__}")
    print(f"Division: {division}, Type: {type(division).__name__}")
    print(f"Floor division: {floor_division}, Type: {type(floor_division).__name__}")


def demonstrate_floating_point_precision() -> None:
    print("\n--- FLOATING-POINT PRECISION ---")

    a = 0.1
    b = 0.2
    expected = 0.3

    result = a + b

    exact_comparison = result == expected
    approximate_comparison = math.isclose(result, expected)

    print(f"0.1 + 0.2: {result}")
    print(f"Expected: {expected}")
    print(f"Exact comparison: {exact_comparison}")
    print(f"Approximate comparison: {approximate_comparison}")
    print(f"Formatted result: {result:.2f}")
    print(f"Float representation: {result.hex()}")


def demonstrate_decimal_arithmetic() -> None:
    print("\n--- DECIMAL ARITHMETIC ---")

    a = Decimal("0.1")
    b = Decimal("0.2")
    expected = Decimal("0.3")

    result = a + b

    print(f"Decimal result: {result}")
    print(f"Exact comparison: {result == expected}")

    price = Decimal("19.99")
    quantity = 3
    total = price * quantity

    print(f"Unit price: {price}")
    print(f"Quantity: {quantity}")
    print(f"Total price: {total}")

    print(f"Decimal from float: {Decimal(0.1)}")
    print(f"Decimal from string: {Decimal('0.1')}")


def demonstrate_fraction_arithmetic() -> None:
    print("\n--- FRACTION ARITHMETIC ---")

    first = Fraction(1, 3)
    second = Fraction(1, 6)

    result = first + second

    print(f"First fraction: {first}")
    print(f"Second fraction: {second}")
    print(f"Sum: {result}")
    print(f"Numerator: {result.numerator}")
    print(f"Denominator: {result.denominator}")
    print(f"Float conversion: {float(result)}")


def demonstrate_complex_numbers() -> None:
    print("\n--- COMPLEX NUMBERS ---")

    first = 3 + 4j
    second = 1 + 2j

    addition = first + second
    multiplication = first * second
    magnitude = abs(first)
    conjugate = first.conjugate()

    print(f"First complex number: {first}")
    print(f"Second complex number: {second}")
    print(f"Real component: {first.real}")
    print(f"Imaginary component: {first.imag}")
    print(f"Addition: {addition}")
    print(f"Multiplication: {multiplication}")
    print(f"Magnitude: {magnitude}")
    print(f"Conjugate: {conjugate}")
    print(f"Type: {type(first).__name__}")


def demonstrate_numeric_utilities() -> None:
    print("\n--- NUMERIC UTILITIES ---")

    value = -15.75

    print(f"Absolute value: {abs(value)}")
    print(f"Rounded value: {round(value, 1)}")
    print(f"Minimum: {min(10, 20, 30)}")
    print(f"Maximum: {max(10, 20, 30)}")
    print(f"Sum: {sum([10, 20, 30])}")
    print(f"Power: {pow(2, 10)}")
    print(f"Modular power: {pow(2, 10, 1000)}")
    print(f"Square root: {math.sqrt(144)}")
    print(f"Floor: {math.floor(value)}")
    print(f"Ceiling: {math.ceil(value)}")
    print(f"Truncation: {math.trunc(value)}")
    print(f"Pi: {math.pi}")


def demonstrate_rounding_behavior() -> None:
    print("\n--- ROUNDING BEHAVIOR ---")

    print(f"round(2.5): {round(2.5)}")
    print(f"round(3.5): {round(3.5)}")
    print(f"round(4.5): {round(4.5)}")
    print(f"round(5.5): {round(5.5)}")
    print(f"round(2.675, 2): {round(2.675, 2)}")

    decimal_value = Decimal("2.675")

    print(f"Decimal rounding: {decimal_value.quantize(Decimal('0.01'))}")


def demonstrate_special_float_values() -> None:
    print("\n--- SPECIAL FLOAT VALUES ---")

    positive_infinity = float("inf")
    negative_infinity = float("-inf")
    not_a_number = float("nan")

    print(f"Positive infinity: {positive_infinity}")
    print(f"Negative infinity: {negative_infinity}")
    print(f"Not a number: {not_a_number}")

    print(f"Is infinity: {math.isinf(positive_infinity)}")
    print(f"Is NaN: {math.isnan(not_a_number)}")
    print(f"Is finite: {math.isfinite(100.0)}")
    print(f"NaN equals itself: {not_a_number == not_a_number}")


def main() -> None:
    demonstrate_integer_type()
    demonstrate_integer_representations()
    demonstrate_float_type()
    demonstrate_arithmetic_operations()
    demonstrate_negative_floor_division()
    demonstrate_mixed_numeric_types()
    demonstrate_floating_point_precision()
    demonstrate_decimal_arithmetic()
    demonstrate_fraction_arithmetic()
    demonstrate_complex_numbers()
    demonstrate_numeric_utilities()
    demonstrate_rounding_behavior()
    demonstrate_special_float_values()


if __name__ == "__main__":
    main()
