from collections.abc import Callable
from inspect import getclosurevars


ENVIRONMENT = "production"

request_count = 0


def demonstrate_local_scope() -> None:
    print("\n--- LOCAL SCOPE ---")

    def calculate():
        used = 550
        capacity = 800

        utilization = used / capacity * 100

        print(f"Local variables: {locals()}")

        return utilization

    result = calculate()

    print(f"Utilization: {result:.2f}%")
    print(f"Used exists in caller: {'used' in locals()}")
    print(f"Capacity exists in caller: {'capacity' in locals()}")


def demonstrate_global_scope() -> None:
    print("\n--- GLOBAL SCOPE ---")

    def display_environment() -> None:
        print(f"Environment: {ENVIRONMENT}")

    display_environment()

    print(f"Global namespace: {globals()['ENVIRONMENT']}")
    print(f"Global name exists: {'ENVIRONMENT' in globals()}")


def demonstrate_variable_shadowing() -> None:
    print("\n--- VARIABLE SHADOWING ---")

    environment = "staging"

    def display_environment() -> None:
        environment = "development"

        print(f"Inner environment: {environment}")

    display_environment()

    print(f"Outer environment: {environment}")
    print(f"Global environment: {ENVIRONMENT}")


def demonstrate_enclosing_scope() -> None:
    print("\n--- ENCLOSING SCOPE ---")

    service = "api"
    environment = "production"

    def display_configuration() -> None:
        print(f"Service: {service}")
        print(f"Environment: {environment}")

    display_configuration()


def demonstrate_builtin_scope() -> None:
    print("\n--- BUILT-IN SCOPE ---")

    measurements = [45, 85, 92, 25, 35]

    print(f"Length: {len(measurements)}")
    print(f"Minimum: {min(measurements)}")
    print(f"Maximum: {max(measurements)}")
    print(f"Total: {sum(measurements)}")

    print(f"len in local namespace: {'len' in locals()}")
    print(f"len in global namespace: {'len' in globals()}")


def demonstrate_legb_resolution() -> None:
    print("\n--- LEGB NAME RESOLUTION ---")

    environment = "staging"

    def local_example() -> None:
        environment = "development"

        print(f"Local: {environment}")

    def enclosing_example() -> None:
        print(f"Enclosing: {environment}")

    def global_example() -> None:
        print(f"Global: {ENVIRONMENT}")

    def builtin_example() -> None:
        print(f"Built-in: {len([10, 20, 30])}")

    local_example()
    enclosing_example()
    global_example()
    builtin_example()


def demonstrate_builtin_shadowing() -> None:
    print("\n--- BUILT-IN NAME SHADOWING ---")

    import builtins

    measurements = [10, 20, 30]

    # Intentional shadowing for demonstration.
    sum = 100

    print(f"Local sum variable: {sum}")

    try:
        sum(measurements)  # type: ignore

    except TypeError as error:
        print(f"Shadowing error: {type(error).__name__}")

    print(f"Built-in sum: {builtins.sum(measurements)}")

    del sum

    # The name remains classified as local.
    try:
        sum(measurements)

    except UnboundLocalError as error:
        print(f"Deleted local name: {type(error).__name__}")


def demonstrate_global_statement() -> None:
    print("\n--- GLOBAL STATEMENT ---")

    global request_count

    request_count = 0

    def register_request() -> None:
        global request_count

        request_count += 1

    print(f"Initial count: {request_count}")

    register_request()
    register_request()
    register_request()

    print(f"Final count: {request_count}")


def demonstrate_unbound_local_error() -> None:
    print("\n--- UNBOUND LOCAL ERROR ---")

    count = 10

    def incorrect() -> None:
        # Assignment makes count local to this function.
        count += 1

        print(count)

    try:
        incorrect()

    except UnboundLocalError as error:
        print(f"Error: {type(error).__name__}")

    print(f"Outer count: {count}")


def demonstrate_nonlocal_statement() -> None:
    print("\n--- NONLOCAL STATEMENT ---")

    count = 0

    def increment() -> None:
        nonlocal count

        count += 1

    print(f"Initial count: {count}")

    increment()
    increment()
    increment()

    print(f"Final count: {count}")


def demonstrate_nested_nonlocal_scope() -> None:
    print("\n--- NESTED NONLOCAL SCOPE ---")

    count = 100

    def middle() -> int:
        count = 10

        def inner() -> None:
            nonlocal count

            count += 5

        inner()

        return count

    result = middle()

    print(f"Outer count: {count}")
    print(f"Nearest enclosing count: {result}")


def demonstrate_mutation_without_nonlocal() -> None:
    print("\n--- MUTATION WITHOUT NONLOCAL ---")

    services = ["api"]

    def register_service(name: str) -> None:
        services.append(name)

    register_service("database")
    register_service("cache")

    print(f"Services: {services}")


def demonstrate_rebinding_with_nonlocal() -> None:
    print("\n--- REBINDING WITH NONLOCAL ---")

    services = ["api"]

    original = services

    def replace_services() -> None:
        nonlocal services

        services = ["database", "cache"]

    replace_services()

    print(f"Current services: {services}")
    print(f"Original services: {original}")
    print(f"Same object: {services is original}")


def create_multiplier(
    factor: int,
) -> Callable[[int], int]:

    def multiply(value: int) -> int:
        return value * factor

    return multiply


def demonstrate_basic_closures() -> None:
    print("\n--- BASIC CLOSURES ---")

    double = create_multiplier(2)

    triple = create_multiplier(3)

    print(f"Double 10: {double(10)}")
    print(f"Triple 10: {triple(10)}")

    print(f"Double 25: {double(25)}")
    print(f"Triple 25: {triple(25)}")

    print(f"Same function object: {double is triple}")


def demonstrate_closure_inspection() -> None:
    print("\n--- CLOSURE INSPECTION ---")

    multiply = create_multiplier(5)

    print(f"Function name: {multiply.__name__}")

    print(f"Qualified name: {multiply.__qualname__}")

    print(f"Free variables: {multiply.__code__.co_freevars}")

    closure = multiply.__closure__

    if closure is not None:
        for name, cell in zip(
            multiply.__code__.co_freevars,
            closure,
            strict=True,
        ):
            print(f"Captured {name}: {cell.cell_contents}")

    variables = getclosurevars(multiply)

    print(f"Nonlocal variables: {variables.nonlocals}")
    print(f"Result: {multiply(10)}")


def demonstrate_closure_binding_behavior() -> None:
    print("\n--- CLOSURE BINDING BEHAVIOR ---")

    threshold = 80

    def is_warning(value: int) -> bool:
        return value >= threshold

    print(f"Threshold before change: {threshold}")
    print(f"85 is warning: {is_warning(85)}")

    threshold = 90

    print(f"Threshold after change: {threshold}")
    print(f"85 is warning: {is_warning(85)}")


def create_counter(
    start: int = 0,
) -> Callable[[], int]:

    count = start

    def increment() -> int:
        nonlocal count

        count += 1

        return count

    return increment


def demonstrate_stateful_closures() -> None:
    print("\n--- STATEFUL CLOSURES ---")

    counter = create_counter()

    print(f"First call: {counter()}")
    print(f"Second call: {counter()}")
    print(f"Third call: {counter()}")


def demonstrate_independent_closures() -> None:
    print("\n--- INDEPENDENT CLOSURE STATE ---")

    api_counter = create_counter(0)

    database_counter = create_counter(100)

    print(f"API: {api_counter()}")
    print(f"Database: {database_counter()}")

    print(f"API: {api_counter()}")
    print(f"Database: {database_counter()}")

    print(f"API: {api_counter()}")


def demonstrate_shared_closure_state() -> None:
    print("\n--- SHARED CLOSURE STATE ---")

    def create_controller() -> tuple[
        Callable[[], int],
        Callable[[], int],
        Callable[[], int],
    ]:

        count = 0

        def increment() -> int:
            nonlocal count

            count += 1

            return count

        def decrement() -> int:
            nonlocal count

            count -= 1

            return count

        def current() -> int:
            return count

        return increment, decrement, current

    increment, decrement, current = create_controller()

    print(f"Initial: {current()}")
    print(f"Increment: {increment()}")
    print(f"Increment: {increment()}")
    print(f"Decrement: {decrement()}")
    print(f"Current: {current()}")


def demonstrate_late_binding_problem() -> None:
    print("\n--- LATE BINDING PROBLEM ---")

    functions: list[Callable[[], int]] = []

    for number in range(1, 4):

        def get_number() -> int:
            return number

        functions.append(get_number)

    results = [function() for function in functions]

    print(f"Expected values: {[1, 2, 3]}")
    print(f"Actual values: {results}")

    first_closure = functions[0].__closure__
    second_closure = functions[1].__closure__

    if first_closure is not None and second_closure is not None:
        print(
            "Shared closure cell:",
            first_closure[0] is second_closure[0],
        )


def demonstrate_late_binding_default_fix() -> None:
    print("\n--- LATE BINDING: DEFAULT ARGUMENT FIX ---")

    functions: list[Callable[[], int]] = []

    for number in range(1, 4):

        def get_number(
            value: int = number,
        ) -> int:

            return value

        functions.append(get_number)

    results = [function() for function in functions]

    print(f"Results: {results}")

    for function in functions:
        print(f"Stored defaults: {function.__defaults__}")


def demonstrate_late_binding_factory_fix() -> None:
    print("\n--- LATE BINDING: FACTORY FUNCTION FIX ---")

    def create_reader(
        value: int,
    ) -> Callable[[], int]:

        def read() -> int:
            return value

        return read

    functions = [create_reader(number) for number in range(1, 4)]

    results = [function() for function in functions]

    print(f"Results: {results}")

    for function in functions:
        variables = getclosurevars(function)

        print(f"Captured state: {variables.nonlocals}")


def demonstrate_comprehension_scope() -> None:
    print("\n--- COMPREHENSION SCOPE ---")

    number = 100

    squares = [number * number for number in range(1, 4)]

    print(f"Squares: {squares}")
    print(f"Outer number: {number}")

    readers = [lambda: value for value in range(1, 4)]

    print(
        "Late-bound comprehension functions:",
        [reader() for reader in readers],
    )

    fixed_readers = [lambda value=value: value for value in range(1, 4)]

    print(
        "Fixed comprehension functions:",
        [reader() for reader in fixed_readers],
    )


def demonstrate_namespace_inspection() -> None:
    print("\n--- NAMESPACE INSPECTION ---")

    service = "api"
    replicas = 3

    def inspect_configuration() -> None:
        port = 8080

        print(f"Service: {service}")
        print(f"Replicas: {replicas}")
        print(f"Port: {port}")

        namespace = locals()

        print(
            "Visible local names:",
            sorted(namespace),
        )

        print(
            "Module environment:",
            globals()["ENVIRONMENT"],
        )

    inspect_configuration()

    variables = getclosurevars(inspect_configuration)

    print(f"Captured variables: {variables.nonlocals}")


def create_resource_monitor(
    hostname: str,
    *,
    warning_threshold: float = 80,
    critical_threshold: float = 90,
) -> tuple[
    Callable[[float], str],
    Callable[[], dict[str, object]],
    Callable[[], None],
]:

    if not (0 <= warning_threshold < critical_threshold <= 100):
        raise ValueError("Invalid threshold configuration")

    sample_count = 0

    total_utilization = 0.0

    warning_count = 0

    critical_count = 0

    invalid_count = 0

    def record(utilization: float) -> str:
        nonlocal sample_count
        nonlocal total_utilization
        nonlocal warning_count
        nonlocal critical_count
        nonlocal invalid_count

        if not 0 <= utilization <= 100:
            invalid_count += 1

            return "INVALID"

        sample_count += 1

        total_utilization += utilization

        if utilization >= critical_threshold:
            critical_count += 1

            return "CRITICAL"

        if utilization >= warning_threshold:
            warning_count += 1

            return "WARNING"

        return "HEALTHY"

    def report() -> dict[str, object]:
        average = total_utilization / sample_count if sample_count else None

        healthy_count = sample_count - warning_count - critical_count

        return {
            "hostname": hostname,
            "warning_threshold": warning_threshold,
            "critical_threshold": critical_threshold,
            "samples": sample_count,
            "healthy": healthy_count,
            "warning": warning_count,
            "critical": critical_count,
            "invalid": invalid_count,
            "average": average,
        }

    def reset() -> None:
        nonlocal sample_count
        nonlocal total_utilization
        nonlocal warning_count
        nonlocal critical_count
        nonlocal invalid_count

        sample_count = 0

        total_utilization = 0.0

        warning_count = 0

        critical_count = 0

        invalid_count = 0

    return record, report, reset


def display_monitor_report(
    report: dict[str, object],
) -> None:

    average = report["average"]

    formatted_average = (
        f"{average:.2f}%" if isinstance(average, (int, float)) else "N/A"
    )

    print(f"\nHost: {report['hostname']}")

    print(f"Valid samples: {report['samples']}")
    print(f"Healthy: {report['healthy']}")
    print(f"Warning: {report['warning']}")
    print(f"Critical: {report['critical']}")
    print(f"Invalid: {report['invalid']}")
    print(f"Average utilization: {formatted_average}")


def demonstrate_resource_monitor() -> None:
    print("\n--- PRACTICAL STATEFUL RESOURCE MONITOR ---")

    api_record, api_report, api_reset = create_resource_monitor(
        "api-01",
        warning_threshold=80,
        critical_threshold=90,
    )

    db_record, db_report, _ = create_resource_monitor(
        "db-01",
        warning_threshold=75,
        critical_threshold=85,
    )

    api_measurements = [
        45,
        85,
        92,
        25,
        35,
        -10,
    ]

    db_measurements = [
        65,
        78,
        88,
        92,
        70,
    ]

    print("\nAPI SERVER MEASUREMENTS")

    for measurement in api_measurements:
        status = api_record(measurement)

        print(f"CPU={measurement}% -> {status}")

    print("\nDATABASE SERVER MEASUREMENTS")

    for measurement in db_measurements:
        status = db_record(measurement)

        print(f"CPU={measurement}% -> {status}")

    print("\nMONITOR REPORTS")

    display_monitor_report(api_report())

    display_monitor_report(db_report())

    print("\nRESETTING API MONITOR")

    api_reset()

    display_monitor_report(api_report())

    print("\nDATABASE MONITOR REMAINS UNCHANGED")

    display_monitor_report(db_report())

    print("\nRECORDING NEW API MEASUREMENT")

    status = api_record(82)

    print(f"CPU=82% -> {status}")

    display_monitor_report(api_report())

    print("\nINVALID THRESHOLD TEST")

    try:
        create_resource_monitor(
            "invalid-host",
            warning_threshold=95,
            critical_threshold=80,
        )

    except ValueError as error:
        print(f"Rejected configuration: {error}")


def main() -> None:
    demonstrate_local_scope()
    demonstrate_global_scope()
    demonstrate_variable_shadowing()
    demonstrate_enclosing_scope()
    demonstrate_builtin_scope()
    demonstrate_legb_resolution()
    demonstrate_builtin_shadowing()
    demonstrate_global_statement()
    demonstrate_unbound_local_error()
    demonstrate_nonlocal_statement()
    demonstrate_nested_nonlocal_scope()
    demonstrate_mutation_without_nonlocal()
    demonstrate_rebinding_with_nonlocal()
    demonstrate_basic_closures()
    demonstrate_closure_inspection()
    demonstrate_closure_binding_behavior()
    demonstrate_stateful_closures()
    demonstrate_independent_closures()
    demonstrate_shared_closure_state()
    demonstrate_late_binding_problem()
    demonstrate_late_binding_default_fix()
    demonstrate_late_binding_factory_fix()
    demonstrate_comprehension_scope()
    demonstrate_namespace_inspection()
    demonstrate_resource_monitor()


if __name__ == "__main__":
    main()
