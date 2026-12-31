from collections.abc import Callable, Iterable
from typing import TypedDict


def demonstrate_functions_as_objects() -> None:
    print("\n--- FUNCTIONS AS OBJECTS ---")

    def greet(name: str) -> str:
        return f"Hello, {name}"

    another_name = greet

    print(f"Original function: {greet('Python')}")
    print(f"Function reference: {another_name('Engineer')}")
    print(f"Same object: {greet is another_name}")
    print(f"Object type: {type(greet).__name__}")
    print(f"Callable: {callable(greet)}")
    print(f"Function name: {greet.__name__}")


def demonstrate_function_collections() -> None:
    print("\n--- FUNCTIONS IN COLLECTIONS ---")

    def start() -> str:
        return "Service started"

    def stop() -> str:
        return "Service stopped"

    def restart() -> str:
        return "Service restarted"

    operations = [start, stop, restart]

    for operation in operations:
        print(f"{operation.__name__}: {operation()}")


def demonstrate_functions_as_arguments() -> None:
    print("\n--- FUNCTIONS AS ARGUMENTS ---")

    def square(value: int) -> int:
        return value**2

    def double(value: int) -> int:
        return value * 2

    def apply_operation(
        value: int,
        operation: Callable[[int], int],
    ) -> int:
        return operation(value)

    print(f"Square: {apply_operation(5, square)}")
    print(f"Double: {apply_operation(5, double)}")


def demonstrate_functions_as_return_values() -> None:
    print("\n--- FUNCTIONS AS RETURN VALUES ---")

    def select_operation(
        operation: str,
    ) -> Callable[[int], int]:

        def square(value: int) -> int:
            return value**2

        def cube(value: int) -> int:
            return value**3

        if operation == "square":
            return square

        if operation == "cube":
            return cube

        raise ValueError(f"Unknown operation: {operation}")

    selected = select_operation("square")

    print(f"Selected function: {selected.__name__}")
    print(f"Result: {selected(5)}")

    selected = select_operation("cube")

    print(f"Selected function: {selected.__name__}")
    print(f"Result: {selected(5)}")

    try:
        select_operation("unknown")

    except ValueError as error:
        print(f"Error: {error}")


def demonstrate_lambda_basics() -> None:
    print("\n--- LAMBDA EXPRESSIONS ---")

    def square(value: int) -> int:
        return value**2

    square_lambda = lambda value: value**2

    print(f"Regular function: {square(5)}")
    print(f"Lambda function: {square_lambda(5)}")
    print(f"Lambda name: {square_lambda.__name__}")
    print(f"Lambda type: {type(square_lambda).__name__}")
    print(f"Callable: {callable(square_lambda)}")


def demonstrate_lambda_arguments() -> None:
    print("\n--- LAMBDA ARGUMENTS ---")

    add = lambda first, second: first + second

    multiply = lambda value, factor=2: value * factor

    total = lambda *values: sum(values)

    configuration = lambda **options: options

    utilization = lambda used, *, capacity: used / capacity * 100

    print(f"Addition: {add(10, 20)}")
    print(f"Default factor: {multiply(5)}")
    print(f"Custom factor: {multiply(5, 3)}")
    print(f"Variable arguments: {total(10, 20, 30)}")

    print(f"Keyword arguments: {configuration(host='api', port=8080)}")

    print(f"Utilization: {utilization(550, capacity=800):.2f}%")


def demonstrate_lambda_expressions() -> None:
    print("\n--- LAMBDA EXPRESSION BEHAVIOR ---")

    classify = lambda value: (
        "CRITICAL" if value >= 90 else "WARNING" if value >= 80 else "HEALTHY"
    )

    normalize = lambda text: text.strip().lower()

    extract = lambda record: (
        record["hostname"],
        record["cpu"],
    )

    print(f"CPU 45: {classify(45)}")
    print(f"CPU 85: {classify(85)}")
    print(f"CPU 92: {classify(92)}")

    print(f"Normalized: {normalize('  API-01  ')}")

    print(f"Extracted: {extract({'hostname': 'api-01', 'cpu': 45})}")


def demonstrate_lambda_closures() -> None:
    print("\n--- LAMBDA CLOSURES ---")

    def create_multiplier(
        factor: int,
    ) -> Callable[[int], int]:

        return lambda value: value * factor

    double = create_multiplier(2)
    triple = create_multiplier(3)

    print(f"Double: {double(10)}")
    print(f"Triple: {triple(10)}")

    threshold = 80

    is_warning = lambda value: value >= threshold

    print(f"Before threshold change: {is_warning(85)}")

    threshold = 90

    print(f"After threshold change: {is_warning(85)}")


def demonstrate_callbacks() -> None:
    print("\n--- CALLBACK FUNCTIONS ---")

    def display_success(message: str) -> None:
        print(f"SUCCESS: {message}")

    def display_failure(message: str) -> None:
        print(f"FAILURE: {message}")

    def deploy_service(
        service: str,
        *,
        available: bool,
        on_success: Callable[[str], None],
        on_failure: Callable[[str], None],
    ) -> None:

        if available:
            on_success(f"{service} deployed")

        else:
            on_failure(f"{service} deployment failed")

    deploy_service(
        "api",
        available=True,
        on_success=display_success,
        on_failure=display_failure,
    )

    deploy_service(
        "database",
        available=False,
        on_success=display_success,
        on_failure=display_failure,
    )


def demonstrate_sorting_with_key_functions() -> None:
    print("\n--- SORTING WITH KEY FUNCTIONS ---")

    services = [
        "monitoring",
        "api",
        "database",
        "cache",
    ]

    print(f"Original: {services}")
    print(f"Alphabetical: {sorted(services)}")
    print(f"By length: {sorted(services, key=len)}")

    names = ["zebra", "Apple", "banana", "Zoo"]

    print(f"Default sorting: {sorted(names)}")
    print(f"Case-insensitive: {sorted(names, key=str.casefold)}")


def demonstrate_structured_sorting() -> None:
    print("\n--- SORTING STRUCTURED DATA ---")

    servers = [
        {"hostname": "api-02", "cpu": 85},
        {"hostname": "db-01", "cpu": 92},
        {"hostname": "api-01", "cpu": 85},
        {"hostname": "cache-01", "cpu": 25},
    ]

    by_cpu = sorted(
        servers,
        key=lambda server: server["cpu"],
        reverse=True,
    )

    print("Descending CPU:")

    for server in by_cpu:
        print(server)

    by_multiple_keys = sorted(
        servers,
        key=lambda server: (
            -server["cpu"],
            server["hostname"],
        ),
    )

    print("\nDescending CPU, ascending hostname:")

    for server in by_multiple_keys:
        print(server)


def demonstrate_min_max_key_functions() -> None:
    print("\n--- MIN AND MAX WITH KEY FUNCTIONS ---")

    servers = [
        ("api-01", 45),
        ("api-02", 85),
        ("db-01", 92),
        ("cache-01", 25),
    ]

    lowest = min(
        servers,
        key=lambda server: server[1],
    )

    highest = max(
        servers,
        key=lambda server: server[1],
    )

    print(f"Lowest utilization: {lowest}")
    print(f"Highest utilization: {highest}")

    print(f"Empty collection fallback: {max([], default=None)}")


def demonstrate_map() -> None:
    print("\n--- MAP FUNCTION ---")

    measurements = [10, 20, 30, 40]

    def double(value: int) -> int:
        return value * 2

    mapped = map(double, measurements)

    print(f"Iterator type: {type(mapped).__name__}")
    print(f"First result: {next(mapped)}")
    print(f"Remaining results: {list(mapped)}")
    print(f"After exhaustion: {list(mapped)}")

    print(f"Lambda transformation: {list(map(lambda value: value**2, measurements))}")


def demonstrate_map_multiple_iterables() -> None:
    print("\n--- MAP WITH MULTIPLE ITERABLES ---")

    used = [550, 400, 900]
    capacity = [800, 800, 1000]

    def calculate_utilization(
        used_value: int,
        capacity_value: int,
    ) -> float:

        return used_value / capacity_value * 100

    utilization = list(map(calculate_utilization, used, capacity))

    print(f"Utilization: {utilization}")

    print(
        f"Unequal iterable lengths: "
        f"{list(map(lambda a, b: a + b, [1, 2, 3], [10, 20]))}"
    )

    try:
        list(
            map(
                lambda a, b: a + b,
                [1, 2, 3],
                [10, 20],
                strict=True,
            )
        )

    except ValueError as error:
        print(f"Strict map error: {type(error).__name__}")


def demonstrate_filter() -> None:
    print("\n--- FILTER FUNCTION ---")

    measurements = [45, 85, 92, 25, 35]

    def is_actionable(value: int) -> bool:
        return value >= 80

    filtered = filter(is_actionable, measurements)

    print(f"Iterator type: {type(filtered).__name__}")
    print(f"First result: {next(filtered)}")
    print(f"Remaining results: {list(filtered)}")
    print(f"After exhaustion: {list(filtered)}")

    print(
        f"Healthy measurements: {list(filter(lambda value: value < 80, measurements))}"
    )


def demonstrate_filter_truthiness() -> None:
    print("\n--- FILTER AND TRUTHINESS ---")

    values = [
        0,
        1,
        None,
        "",
        "api",
        False,
        True,
        [],
        [10],
    ]

    truthy_values = list(filter(None, values))

    print(f"Original: {values}")
    print(f"Truthy values: {truthy_values}")

    optional_values = [0, None, 10, None, 20]

    without_none = list(
        filter(
            lambda value: value is not None,
            optional_values,
        )
    )

    print(f"Without None: {without_none}")


def demonstrate_lazy_evaluation() -> None:
    print("\n--- LAZY EVALUATION ---")

    def transform(value: int) -> int:
        print(f"Transforming {value}")

        return value * 10

    def predicate(value: int) -> bool:
        print(f"Checking {value}")

        return value >= 20

    transformed = map(transform, [1, 2, 3, 4])

    filtered = filter(predicate, transformed)

    print("Pipeline created")
    print("No input values processed yet")

    print("\nRequesting first result")

    first = next(filtered)

    print(f"First accepted result: {first}")

    print("\nConsuming remaining results")

    remaining = list(filtered)

    print(f"Remaining results: {remaining}")


def demonstrate_any_and_all() -> None:
    print("\n--- ANY AND ALL ---")

    measurements = [45, 85, 92, 25, 35]

    print(f"Any critical: {any(value >= 90 for value in measurements)}")

    print(f"All healthy: {all(value < 80 for value in measurements)}")

    print(f"All valid: {all(0 <= value <= 100 for value in measurements)}")

    print(f"Any empty: {any([])}")
    print(f"All empty: {all([])}")

    def is_critical(value: int) -> bool:
        print(f"Checking CPU: {value}")

        return value >= 90

    print("\nShort-circuit evaluation:")

    result = any(is_critical(value) for value in measurements)

    print(f"Critical found: {result}")


def demonstrate_comprehension_alternatives() -> None:
    print("\n--- MAP, FILTER AND COMPREHENSIONS ---")

    measurements = [45, 85, 92, 25, 35]

    mapped = list(
        map(
            lambda value: value * 2,
            measurements,
        )
    )

    comprehension = [value * 2 for value in measurements]

    print(f"Map result: {mapped}")
    print(f"Comprehension: {comprehension}")
    print(f"Equal results: {mapped == comprehension}")

    pipeline = list(
        map(
            lambda value: value * 2,
            filter(
                lambda value: value >= 80,
                measurements,
            ),
        )
    )

    combined_comprehension = [value * 2 for value in measurements if value >= 80]

    print(f"Map/filter pipeline: {pipeline}")
    print(f"Combined comprehension: {combined_comprehension}")


def demonstrate_dispatch_table() -> None:
    print("\n--- FUNCTION DISPATCH TABLE ---")

    def start(service: str) -> str:
        return f"Starting {service}"

    def stop(service: str) -> str:
        return f"Stopping {service}"

    def restart(service: str) -> str:
        return f"Restarting {service}"

    operations: dict[
        str,
        Callable[[str], str],
    ] = {
        "start": start,
        "stop": stop,
        "restart": restart,
    }

    def execute(
        operation: str,
        service: str,
    ) -> str:

        handler = operations.get(operation)

        if handler is None:
            raise ValueError(f"Unsupported operation: {operation}")

        return handler(service)

    print(execute("start", "api"))
    print(execute("restart", "database"))
    print(execute("stop", "cache"))

    try:
        execute("delete", "api")

    except ValueError as error:
        print(f"Rejected operation: {error}")


def demonstrate_function_composition() -> None:
    print("\n--- FUNCTION COMPOSITION ---")

    def strip_text(value: str) -> str:
        return value.strip()

    def lowercase(value: str) -> str:
        return value.lower()

    def replace_spaces(value: str) -> str:
        return value.replace(" ", "-")

    def compose(
        outer: Callable[[str], str],
        inner: Callable[[str], str],
    ) -> Callable[[str], str]:

        def combined(value: str) -> str:
            return outer(inner(value))

        return combined

    normalize = compose(
        replace_spaces,
        compose(lowercase, strip_text),
    )

    original = "  Production API Server  "

    print(f"Original: {original!r}")
    print(f"Normalized: {normalize(original)}")


def demonstrate_processing_pipeline() -> None:
    print("\n--- CONFIGURABLE PROCESSING PIPELINE ---")

    def run_pipeline(
        value: str,
        operations: Iterable[Callable[[str], str]],
    ) -> str:

        result = value

        for operation in operations:
            result = operation(result)

            print(f"After {operation.__name__}: {result!r}")

        return result

    def replace_spaces(value: str) -> str:
        return value.replace(" ", "-")

    operations = [
        str.strip,
        str.lower,
        replace_spaces,
    ]

    result = run_pipeline(
        "  Production API Server  ",
        operations,
    )

    print(f"Final result: {result}")


def demonstrate_callable_objects() -> None:
    print("\n--- CALLABLE OBJECTS ---")

    def greet() -> str:
        return "Hello"

    values = [
        greet,
        lambda: "Lambda",
        str,
        len,
        42,
        "api",
        None,
    ]

    for value in values:
        name = getattr(
            value,
            "__name__",
            type(value).__name__,
        )

        print(f"{name}: callable={callable(value)}")


class Server(TypedDict):
    hostname: str
    environment: str
    cpu: int
    memory: int
    enabled: bool


class ServerReport(TypedDict):
    hostname: str
    environment: str
    cpu: int
    memory: int
    severity: str
    maximum_utilization: int


def classify_utilization(value: int) -> str:
    if not 0 <= value <= 100:
        raise ValueError(f"Invalid utilization: {value}")

    if value >= 90:
        return "CRITICAL"

    if value >= 80:
        return "WARNING"

    return "HEALTHY"


def create_environment_filter(
    environment: str,
) -> Callable[[Server], bool]:

    def matches(server: Server) -> bool:
        return server["enabled"] and server["environment"] == environment

    return matches


def build_server_report(
    server: Server,
) -> ServerReport:

    cpu = server["cpu"]
    memory = server["memory"]

    classify_utilization(cpu)
    classify_utilization(memory)

    maximum = max(cpu, memory)

    return {
        "hostname": server["hostname"],
        "environment": server["environment"],
        "cpu": cpu,
        "memory": memory,
        "severity": classify_utilization(maximum),
        "maximum_utilization": maximum,
    }


def select_servers(
    servers: Iterable[Server],
    predicate: Callable[[Server], bool],
) -> list[Server]:

    return list(filter(predicate, servers))


def transform_servers(
    servers: Iterable[Server],
    transformer: Callable[[Server], ServerReport],
) -> list[ServerReport]:

    return list(map(transformer, servers))


def sort_reports(
    reports: Iterable[ServerReport],
    key_function: Callable[[ServerReport], int],
    *,
    descending: bool = False,
) -> list[ServerReport]:

    return sorted(
        reports,
        key=key_function,
        reverse=descending,
    )


def display_report(report: ServerReport) -> None:
    print(
        f"{report['hostname']:12} "
        f"{report['environment']:12} "
        f"CPU={report['cpu']:3}% "
        f"MEM={report['memory']:3}% "
        f"{report['severity']}"
    )


def display_summary(
    reports: list[ServerReport],
) -> None:

    healthy = sum(report["severity"] == "HEALTHY" for report in reports)

    warnings = sum(report["severity"] == "WARNING" for report in reports)

    critical = sum(report["severity"] == "CRITICAL" for report in reports)

    average_cpu = (
        sum(report["cpu"] for report in reports) / len(reports) if reports else None
    )

    average_memory = (
        sum(report["memory"] for report in reports) / len(reports) if reports else None
    )

    if not reports:
        overall = "UNKNOWN"

    elif any(report["severity"] == "CRITICAL" for report in reports):
        overall = "CRITICAL"

    elif any(report["severity"] == "WARNING" for report in reports):
        overall = "WARNING"

    else:
        overall = "HEALTHY"

    print(f"Total servers: {len(reports)}")
    print(f"Healthy: {healthy}")
    print(f"Warning: {warnings}")
    print(f"Critical: {critical}")

    if average_cpu is not None:
        print(f"Average CPU: {average_cpu:.2f}%")
    else:
        print("Average CPU: N/A")

    if average_memory is not None:
        print(f"Average memory: {average_memory:.2f}%")
    else:
        print("Average memory: N/A")

    print(f"Overall status: {overall}")


def demonstrate_resource_processing() -> None:
    print("\n--- PRACTICAL RESOURCE PROCESSING ENGINE ---")

    servers: list[Server] = [
        {
            "hostname": "api-01",
            "environment": "production",
            "cpu": 45,
            "memory": 60,
            "enabled": True,
        },
        {
            "hostname": "api-02",
            "environment": "production",
            "cpu": 85,
            "memory": 72,
            "enabled": True,
        },
        {
            "hostname": "db-01",
            "environment": "production",
            "cpu": 92,
            "memory": 95,
            "enabled": True,
        },
        {
            "hostname": "cache-01",
            "environment": "staging",
            "cpu": 25,
            "memory": 40,
            "enabled": True,
        },
        {
            "hostname": "worker-01",
            "environment": "staging",
            "cpu": 35,
            "memory": 50,
            "enabled": False,
        },
    ]

    production_filter = create_environment_filter("production")

    staging_filter = create_environment_filter("staging")

    production_servers = select_servers(
        servers,
        production_filter,
    )

    staging_servers = select_servers(
        servers,
        staging_filter,
    )

    production_reports = transform_servers(
        production_servers,
        build_server_report,
    )

    staging_reports = transform_servers(
        staging_servers,
        build_server_report,
    )

    ordered_reports = sort_reports(
        production_reports,
        lambda report: report["maximum_utilization"],
        descending=True,
    )

    print("\nPRODUCTION RESOURCE REPORT")

    for report in ordered_reports:
        display_report(report)

    print("\nACTIONABLE PRODUCTION SERVERS")

    actionable = list(
        filter(
            lambda report: report["severity"] in {"WARNING", "CRITICAL"},
            ordered_reports,
        )
    )

    for report in actionable:
        display_report(report)

    print("\nPRODUCTION SUMMARY")

    display_summary(production_reports)

    print("\nSTAGING RESOURCE REPORT")

    for report in staging_reports:
        display_report(report)

    print("\nSTAGING SUMMARY")

    display_summary(staging_reports)

    print("\nALL ENABLED SERVERS")

    enabled_servers = select_servers(
        servers,
        lambda server: server["enabled"],
    )

    enabled_reports = transform_servers(
        enabled_servers,
        build_server_report,
    )

    display_summary(enabled_reports)

    print("\nEMPTY ENVIRONMENT SUMMARY")

    development_servers = select_servers(
        servers,
        create_environment_filter("development"),
    )

    development_reports = transform_servers(
        development_servers,
        build_server_report,
    )

    display_summary(development_reports)


def main() -> None:
    demonstrate_functions_as_objects()
    demonstrate_function_collections()
    demonstrate_functions_as_arguments()
    demonstrate_functions_as_return_values()
    demonstrate_lambda_basics()
    demonstrate_lambda_arguments()
    demonstrate_lambda_expressions()
    demonstrate_lambda_closures()
    demonstrate_callbacks()
    demonstrate_sorting_with_key_functions()
    demonstrate_structured_sorting()
    demonstrate_min_max_key_functions()
    demonstrate_map()
    demonstrate_map_multiple_iterables()
    demonstrate_filter()
    demonstrate_filter_truthiness()
    demonstrate_lazy_evaluation()
    demonstrate_any_and_all()
    demonstrate_comprehension_alternatives()
    demonstrate_dispatch_table()
    demonstrate_function_composition()
    demonstrate_processing_pipeline()
    demonstrate_callable_objects()
    demonstrate_resource_processing()


if __name__ == "__main__":
    main()
