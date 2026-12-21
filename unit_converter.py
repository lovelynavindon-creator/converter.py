"""
Smart Unit Converter (Command Line)
Supports Length (km, m, cm, inch), Weight (kg, g, lb), and Temperature (C, F, K).
Handles invalid inputs gracefully without crashing.
"""

# Length conversion factors relative to 1 meter (m)
LENGTH_FACTORS = {
    "km": 1000.0,
    "m": 1.0,
    "cm": 0.01,
    "inch": 0.0254,
}

# Weight conversion factors relative to 1 kilogram (kg)
WEIGHT_FACTORS = {
    "kg": 1.0,
    "g": 0.001,
    "lb": 0.45359237,
}


def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """
    Convert a length value between km, m, cm, and inch.

    Args:
        value (float): The numeric length value to convert.
        from_unit (str): The source unit ('km', 'm', 'cm', 'inch').
        to_unit (str): The target unit ('km', 'm', 'cm', 'inch').

    Returns:
        float: The converted length value.

    Raises:
        ValueError: If either unit is not supported or value is negative.
    """
    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()

    if from_unit not in LENGTH_FACTORS:
        raise ValueError(f"Unknown length unit: '{from_unit}'. Supported: km, m, cm, inch.")
    if to_unit not in LENGTH_FACTORS:
        raise ValueError(f"Unknown length unit: '{to_unit}'. Supported: km, m, cm, inch.")
    if value < 0:
        raise ValueError("Length cannot be negative.")

    meters = value * LENGTH_FACTORS[from_unit]
    return meters / LENGTH_FACTORS[to_unit]


def convert_weight(value: float, from_unit: str, to_unit: str) -> float:
    """
    Convert a weight value between kg, g, and lb.

    Args:
        value (float): The numeric weight value to convert.
        from_unit (str): The source unit ('kg', 'g', 'lb').
        to_unit (str): The target unit ('kg', 'g', 'lb').

    Returns:
        float: The converted weight value.

    Raises:
        ValueError: If either unit is not supported or value is negative.
    """
    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()

    if from_unit not in WEIGHT_FACTORS:
        raise ValueError(f"Unknown weight unit: '{from_unit}'. Supported: kg, g, lb.")
    if to_unit not in WEIGHT_FACTORS:
        raise ValueError(f"Unknown weight unit: '{to_unit}'. Supported: kg, g, lb.")
    if value < 0:
        raise ValueError("Weight cannot be negative.")

    kilograms = value * WEIGHT_FACTORS[from_unit]
    return kilograms / WEIGHT_FACTORS[to_unit]


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """
    Convert a temperature value between Celsius (C), Fahrenheit (F), and Kelvin (K).

    Args:
        value (float): The numeric temperature value to convert.
        from_unit (str): The source unit ('C', 'F', 'K').
        to_unit (str): The target unit ('C', 'F', 'K').

    Returns:
        float: The converted temperature value.

    Raises:
        ValueError: If either unit is unknown or if temperature is below absolute zero.
    """
    from_unit = from_unit.strip().upper()
    to_unit = to_unit.strip().upper()

    valid_units = {"C", "F", "K"}
    if from_unit not in valid_units:
        raise ValueError(f"Unknown temperature unit: '{from_unit}'. Supported: C, F, K.")
    if to_unit not in valid_units:
        raise ValueError(f"Unknown temperature unit: '{to_unit}'. Supported: C, F, K.")

    # Convert input to Kelvin first to check absolute zero consistently
    if from_unit == "C":
        kelvin = value + 273.15
    elif from_unit == "F":
        kelvin = (value - 32) * 5 / 9 + 273.15
    else:
        kelvin = value

    if kelvin < -1e-9:
        raise ValueError(
            f"Temperature {value} {from_unit} is below absolute zero (-273.15 C / -459.67 F / 0 K)."
        )

    # Clamp tiny floating-point negatives to 0.0
    if kelvin < 0:
        kelvin = 0.0

    # Convert Kelvin to target unit
    if to_unit == "C":
        return kelvin - 273.15
    elif to_unit == "F":
        return (kelvin - 273.15) * 9 / 5 + 32
    else:
        return kelvin


def display_menu() -> None:
    """Print the main category menu."""
    print("\n" + "=" * 40)
    print("         SMART UNIT CONVERTER")
    print("=" * 40)
    print("1. Length      (km, m, cm, inch)")
    print("2. Weight      (kg, g, lb)")
    print("3. Temperature (C, F, K)")
    print("4. Quit")
    print("=" * 40)


def get_float_input(prompt: str) -> float:
    """Safely prompt the user for a numeric value."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Invalid number! Please enter a valid numeric value (e.g., 10 or 3.5).")


def main() -> None:
    """Run the interactive command-line unit converter loop."""
    while True:
        try:
            display_menu()
            choice = input("Choose an option (1-4): ").strip()

            if choice == "4" or choice.lower() == "q":
                print("Goodbye!")
                break

            if choice not in {"1", "2", "3"}:
                print("Invalid choice. Please enter 1, 2, 3, or 4.")
                continue

            if choice == "1":
                from_unit = input("From unit (km, m, cm, inch): ").strip()
                to_unit = input("To unit   (km, m, cm, inch): ").strip()
                value = get_float_input("Enter value to convert: ")
                result = convert_length(value, from_unit, to_unit)
                print(f"\nResult: {value} {from_unit.lower()} = {result:.4f} {to_unit.lower()}")

            elif choice == "2":
                from_unit = input("From unit (kg, g, lb): ").strip()
                to_unit = input("To unit   (kg, g, lb): ").strip()
                value = get_float_input("Enter value to convert: ")
                result = convert_weight(value, from_unit, to_unit)
                print(f"\nResult: {value} {from_unit.lower()} = {result:.4f} {to_unit.lower()}")

            elif choice == "3":
                from_unit = input("From unit (C, F, K): ").strip()
                to_unit = input("To unit   (C, F, K): ").strip()
                value = get_float_input("Enter value to convert: ")
                result = convert_temperature(value, from_unit, to_unit)
                print(f"\nResult: {value} {from_unit.upper()} = {result:.2f} {to_unit.upper()}")

        except ValueError as err:
            print(f"\nError: {err}")
        except (KeyboardInterrupt, EOFError):
            print("\nInput interrupted. Exiting gracefully.")
            break
        except Exception as err:
            print(f"\nAn unexpected error occurred: {err}")

        again = input("\nDo you want to convert another value? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
