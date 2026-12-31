def greet() -> None:
    print("Welcome to Modern Python Engineering")


def demonstrate_function_definition() -> None:
    print("\n--- FUNCTION DEFINITION ---")

    print("Before function call")

    greet()

    print("After function call")


def demonstrate_function_object() -> None:
    print("\n--- FUNCTION OBJECT ---")

    print(f"Object type: {type(greet).__name__}")
    print(f"Function name: {greet.__name__}")
    print(f"Callable: {callable(greet)}")

    another_name = greet

    print(f"Same object: {another_name is greet}")

    another_name()


def greet_user(name: str) -> None:
    print(f"Welcome, {name}")


def demonstrate_parameters_and_arguments() -> None:
    print("\n--- PARAMETERS AND ARGUMENTS ---")

    greet_user("Alice")
    greet_user("Bob")
    greet_user("Charlie")


def calculate_utilization(
    used: int,
    capacity: int,
) -> float:
    return used / capacity * 100


def demonstrate_return_values() -> None:
    print("\n--- RETURN VALUES ---")

    utilization = calculate_utilization(550, 800)

    print(f"CPU utilization: {utilization:.2f}%")

    memory = calculate_utilization(650, 800)

    print(f"Memory utilization: {memory:.2f}%")


def demonstrate_positional_arguments() -> None:
    print("\n--- POSITIONAL ARGUMENTS ---")

    correct = calculate_utilization(550, 800)

    reversed_arguments = calculate_utilization(800, 550)

    print(f"Correct order: {correct:.2f}%")
    print(f"Reversed order: {reversed_arguments:.2f}%")


def demonstrate_keyword_arguments() -> None:
    print("\n--- KEYWORD ARGUMENTS ---")

    first = calculate_utilization(
        used=550,
        capacity=800,
    )

    second = calculate_utilization(
        capacity=800,
        used=550,
    )

    mixed = calculate_utilization(
        550,
        capacity=800,
    )

    print(f"First result: {first:.2f}%")
    print(f"Second result: {second:.2f}%")
    print(f"Mixed arguments: {mixed:.2f}%")
    print(f"Equal results: {first == second == mixed}")


def display_message(message: str) -> None:
    print(message)


def create_message(message: str) -> str:
    return f"INFO: {message}"


def demonstrate_print_versus_return() -> None:
    print("\n--- PRINT VERSUS RETURN ---")

    printed_result = display_message("Service started")

    returned_result = create_message("Service started")

    print(f"Printed result: {printed_result}")
    print(f"Returned result: {returned_result}")


def implicit_return() -> None:
    print("Executing function without return statement")


def explicit_none_return() -> None:
    return None


def empty_return() -> None:
    return


def demonstrate_none_return() -> None:
    print("\n--- NONE RETURN VALUES ---")

    first = implicit_return()
    second = explicit_none_return()
    third = empty_return()

    print(f"Implicit return: {first}")
    print(f"Explicit None: {second}")
    print(f"Empty return: {third}")

    print(f"All are None: {first is second is third is None}")


def classify_cpu(cpu: float) -> str:
    if not 0 <= cpu <= 100:
        return "INVALID"

    if cpu >= 90:
        return "CRITICAL"

    if cpu >= 80:
        return "WARNING"

    return "HEALTHY"


def demonstrate_early_returns() -> None:
    print("\n--- EARLY RETURNS ---")

    measurements = [-10, 45, 85, 92, 150]

    for measurement in measurements:
        status = classify_cpu(measurement)

        print(f"CPU={measurement}% -> {status}")


def calculate_statistics(
    measurements: list[int],
) -> tuple[int, int, float]:

    minimum = min(measurements)
    maximum = max(measurements)
    average = sum(measurements) / len(measurements)

    return minimum, maximum, average


def demonstrate_multiple_return_values() -> None:
    print("\n--- MULTIPLE RETURN VALUES ---")

    measurements = [45, 85, 92, 25, 35]

    result = calculate_statistics(measurements)

    print(f"Returned object: {result}")
    print(f"Returned type: {type(result).__name__}")

    minimum, maximum, average = result

    print(f"Minimum: {minimum}")
    print(f"Maximum: {maximum}")
    print(f"Average: {average:.2f}")


def demonstrate_returned_collections() -> None:
    print("\n--- RETURNING COLLECTIONS ---")

    def select_alerts(
        measurements: list[int],
    ) -> list[int]:

        return [measurement for measurement in measurements if measurement >= 80]

    def create_status_mapping(
        measurements: list[int],
    ) -> dict[int, str]:

        return {measurement: classify_cpu(measurement) for measurement in measurements}

    measurements = [45, 85, 92, 25, 35]

    alerts = select_alerts(measurements)

    statuses = create_status_mapping(measurements)

    print(f"Alerts: {alerts}")
    print(f"Statuses: {statuses}")


def calculate_available_capacity(
    used: int,
    capacity: int,
) -> int:

    available = capacity - used

    return available


def demonstrate_local_variables() -> None:
    print("\n--- LOCAL VARIABLES ---")

    available = 999

    result = calculate_available_capacity(550, 800)

    print(f"Function result: {result}")
    print(f"Caller variable: {available}")


def demonstrate_independent_function_calls() -> None:
    print("\n--- INDEPENDENT FUNCTION CALLS ---")

    def calculate_total(
        price: int,
        quantity: int,
    ) -> int:

        total = price * quantity

        return total

    first = calculate_total(100, 3)
    second = calculate_total(200, 2)
    third = calculate_total(50, 5)

    print(f"First call: {first}")
    print(f"Second call: {second}")
    print(f"Third call: {third}")


def update_measurements(
    measurements: list[int],
) -> None:

    measurements.append(95)


def create_updated_measurements(
    measurements: list[int],
) -> list[int]:

    return [*measurements, 95]


def demonstrate_mutable_arguments() -> None:
    print("\n--- MUTABLE FUNCTION ARGUMENTS ---")

    original = [45, 85, 92]

    independent = create_updated_measurements(original)

    print(f"Original before mutation: {original}")
    print(f"Independent result: {independent}")

    update_measurements(original)

    print(f"Original after mutation: {original}")
    print(f"Independent result: {independent}")
    print(f"Same object: {original is independent}")


def reassign_value(value: int) -> int:
    value = value + 100

    return value


def demonstrate_argument_rebinding() -> None:
    print("\n--- ARGUMENT REBINDING ---")

    number = 50

    result = reassign_value(number)

    print(f"Original value: {number}")
    print(f"Returned value: {result}")


def add_values(first: int, second: int) -> int:
    return first + second


def demonstrate_function_annotations() -> None:
    print("\n--- FUNCTION ANNOTATIONS ---")

    result = add_values(10, 20)

    print(f"Annotations: {add_values.__annotations__}")
    print(f"Result: {result}")
    print(f"Result type: {type(result).__name__}")

    # Intentional annotation mismatch for demonstration.
    # Python does not automatically enforce type annotations.

    unexpected = add_values("10", "20")  # type: ignore

    print(f"Unexpected result: {unexpected}")
    print(f"Unexpected type: {type(unexpected).__name__}")


def calculate_percentage(
    value: float,
    total: float,
) -> float:
    """Calculate a percentage from a value and a nonzero total."""

    return value / total * 100


def demonstrate_function_docstrings() -> None:
    print("\n--- FUNCTION DOCSTRINGS ---")

    print(f"Function: {calculate_percentage.__name__}")
    print(f"Documentation: {calculate_percentage.__doc__}")

    result = calculate_percentage(25, 200)

    print(f"Percentage: {result:.2f}%")


def demonstrate_argument_errors() -> None:
    print("\n--- FUNCTION ARGUMENT ERRORS ---")

    try:
        calculate_utilization(550)  # type: ignore

    except TypeError as error:
        print(f"Missing argument: {type(error).__name__}")

    try:
        calculate_utilization(550, 800, 100)  # type: ignore

    except TypeError as error:
        print(f"Too many arguments: {type(error).__name__}")

    try:
        calculate_utilization(
            550,
            used=600,
            capacity=800,
        )  # type: ignore

    except TypeError as error:
        print(f"Duplicate argument: {type(error).__name__}")

    try:
        calculate_utilization(550, 0)

    except ZeroDivisionError as error:
        print(f"Invalid capacity: {type(error).__name__}")


def calculate_resource_status(
    used: int,
    capacity: int,
) -> tuple[float, str]:

    utilization = calculate_utilization(
        used,
        capacity,
    )

    status = classify_cpu(utilization)

    return utilization, status


def demonstrate_nested_function_calls() -> None:
    print("\n--- NESTED FUNCTION CALLS ---")

    utilization, status = calculate_resource_status(
        680,
        800,
    )

    print(f"Utilization: {utilization:.2f}%")
    print(f"Status: {status}")


def validate_resource(
    used: int,
    capacity: int,
) -> bool:

    return capacity > 0 and used >= 0 and used <= capacity


def analyze_resource(
    name: str,
    used: int,
    capacity: int,
) -> tuple[str, float | None, str]:

    if not validate_resource(used, capacity):
        return name, None, "INVALID"

    utilization = calculate_utilization(
        used,
        capacity,
    )

    status = classify_cpu(utilization)

    return name, utilization, status


def analyze_server(
    hostname: str,
    resources: list[tuple[str, int, int]],
) -> tuple[
    str,
    list[tuple[str, float | None, str]],
    str,
]:

    results = [
        analyze_resource(name, used, capacity) for name, used, capacity in resources
    ]

    statuses = [status for _, _, status in results]

    if "INVALID" in statuses:
        overall_status = "INVALID"

    elif "CRITICAL" in statuses:
        overall_status = "CRITICAL"

    elif "WARNING" in statuses:
        overall_status = "WARNING"

    elif statuses:
        overall_status = "HEALTHY"

    else:
        overall_status = "UNKNOWN"

    return hostname, results, overall_status


def display_server_report(
    hostname: str,
    resources: list[tuple[str, float | None, str]],
    overall_status: str,
) -> None:

    print(f"\nServer: {hostname}")

    print("-" * 48)

    print(f"{'RESOURCE':<15}{'UTILIZATION':>15}{'STATUS':>18}")

    print("-" * 48)

    for name, utilization, status in resources:
        formatted = f"{utilization:.2f}%" if utilization is not None else "N/A"

        print(f"{name:<15}{formatted:>15}{status:>18}")

    print("-" * 48)

    print(f"Overall status: {overall_status}")


def demonstrate_resource_monitor() -> None:
    print("\n--- PRACTICAL RESOURCE MONITOR ---")

    servers = [
        (
            "api-01",
            [
                ("CPU", 550, 800),
                ("Memory", 650, 800),
                ("Disk", 400, 1000),
            ],
        ),
        (
            "db-01",
            [
                ("CPU", 920, 1000),
                ("Memory", 950, 1000),
                ("Disk", 850, 1000),
            ],
        ),
        (
            "cache-01",
            [
                ("CPU", 250, 1000),
                ("Memory", 400, 1000),
                ("Disk", 300, 1000),
            ],
        ),
        (
            "worker-01",
            [
                ("CPU", 450, 0),
                ("Memory", 500, 1000),
                ("Disk", 300, 1000),
            ],
        ),
    ]

    results = [analyze_server(hostname, resources) for hostname, resources in servers]

    for hostname, resources, overall_status in results:
        display_server_report(
            hostname,
            resources,
            overall_status,
        )

    statuses = [
        "HEALTHY",
        "WARNING",
        "CRITICAL",
        "INVALID",
        "UNKNOWN",
    ]

    summary = {
        status: sum(1 for _, _, overall_status in results if overall_status == status)
        for status in statuses
    }

    actionable = summary["WARNING"] + summary["CRITICAL"] + summary["INVALID"]

    print("\nRESOURCE MONITOR SUMMARY")

    print(f"Total servers: {len(results)}")

    for status, count in summary.items():
        print(f"{status:<12}: {count}")

    print(f"Servers requiring attention: {actionable}")


def main() -> None:
    demonstrate_function_definition()
    demonstrate_function_object()
    demonstrate_parameters_and_arguments()
    demonstrate_return_values()
    demonstrate_positional_arguments()
    demonstrate_keyword_arguments()
    demonstrate_print_versus_return()
    demonstrate_none_return()
    demonstrate_early_returns()
    demonstrate_multiple_return_values()
    demonstrate_returned_collections()
    demonstrate_local_variables()
    demonstrate_independent_function_calls()
    demonstrate_mutable_arguments()
    demonstrate_argument_rebinding()
    demonstrate_function_annotations()
    demonstrate_function_docstrings()
    demonstrate_argument_errors()
    demonstrate_nested_function_calls()
    demonstrate_resource_monitor()


if __name__ == "__main__":
    main()
