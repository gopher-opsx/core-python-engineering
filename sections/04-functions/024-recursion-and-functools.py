from functools import (
    cache,
    lru_cache,
    partial,
    Placeholder,
    reduce,
)
from math import gcd
from typing import TypedDict


def demonstrate_basic_recursion() -> None:
    print("\n--- BASIC RECURSION ---")

    def countdown(number: int) -> None:
        if number <= 0:
            print("Complete")
            return

        print(number)
        countdown(number - 1)

    countdown(5)


def demonstrate_recursive_execution() -> None:
    print("\n--- RECURSIVE EXECUTION ---")

    def calculate_sum(number: int) -> int:
        print(f"Entering: {number}")

        if number == 0:
            print("Base case reached")
            return 0

        result = number + calculate_sum(number - 1)

        print(f"Returning: {number} -> {result}")

        return result

    print(f"Final result: {calculate_sum(4)}")


def demonstrate_factorial() -> None:
    print("\n--- RECURSIVE FACTORIAL ---")

    def factorial(number: int) -> int:
        if number < 0:
            raise ValueError("Factorial requires a non-negative integer")

        if number <= 1:
            return 1

        return number * factorial(number - 1)

    print(f"Factorial of 0: {factorial(0)}")
    print(f"Factorial of 1: {factorial(1)}")
    print(f"Factorial of 5: {factorial(5)}")

    try:
        factorial(-1)

    except ValueError as error:
        print(f"Error: {error}")


def demonstrate_recursive_search() -> None:
    print("\n--- RECURSIVE BINARY SEARCH ---")

    def binary_search(
        values: list[int],
        target: int,
        left: int,
        right: int,
    ) -> int | None:

        if left > right:
            return None

        middle = (left + right) // 2

        print(f"left={left}, right={right}, middle={middle}, value={values[middle]}")

        if values[middle] == target:
            return middle

        if target < values[middle]:
            return binary_search(
                values,
                target,
                left,
                middle - 1,
            )

        return binary_search(
            values,
            target,
            middle + 1,
            right,
        )

    values = [10, 20, 30, 40, 50, 60, 70]

    print(f"Target 60: {binary_search(values, 60, 0, len(values) - 1)}")

    print(f"Target 35: {binary_search(values, 35, 0, len(values) - 1)}")


def demonstrate_recursive_gcd() -> None:
    print("\n--- RECURSIVE GREATEST COMMON DIVISOR ---")

    def recursive_gcd(first: int, second: int) -> int:
        if second == 0:
            return abs(first)

        return recursive_gcd(
            second,
            first % second,
        )

    print(f"Recursive GCD: {recursive_gcd(48, 18)}")
    print(f"Standard library GCD: {gcd(48, 18)}")
    print(f"Negative input: {recursive_gcd(-48, 18)}")
    print(f"Zero input: {recursive_gcd(48, 0)}")


def demonstrate_recursive_tree_traversal() -> None:
    print("\n--- RECURSIVE TREE TRAVERSAL ---")

    infrastructure = {
        "production": {
            "application": {
                "api-01": 45,
                "api-02": 85,
            },
            "database": {
                "db-01": 92,
            },
        },
        "staging": {
            "application": {
                "cache-01": 25,
                "worker-01": 35,
            },
        },
    }

    def traverse(
        node: dict,
        path: tuple[str, ...] = (),
    ) -> None:

        for name, value in node.items():
            current_path = (*path, name)

            if isinstance(value, dict):
                traverse(value, current_path)

            else:
                print(f"{'/'.join(current_path)}: {value}%")

    traverse(infrastructure)


def demonstrate_recursive_flattening() -> None:
    print("\n--- RECURSIVE COLLECTION FLATTENING ---")

    def flatten(values: list) -> list[int]:
        result: list[int] = []

        for value in values:
            if isinstance(value, list):
                result.extend(flatten(value))

            else:
                result.append(value)

        return result

    nested = [
        10,
        [20, 30],
        [40, [50, 60]],
        70,
    ]

    print(f"Nested: {nested}")
    print(f"Flattened: {flatten(nested)}")
    print(f"Empty: {flatten([])}")


def demonstrate_recursive_vs_iterative() -> None:
    print("\n--- RECURSIVE VS ITERATIVE ---")

    def recursive_factorial(number: int) -> int:
        if number <= 1:
            return 1

        return number * recursive_factorial(number - 1)

    def iterative_factorial(number: int) -> int:
        result = 1

        for value in range(2, number + 1):
            result *= value

        return result

    recursive_result = recursive_factorial(6)
    iterative_result = iterative_factorial(6)

    print(f"Recursive: {recursive_result}")
    print(f"Iterative: {iterative_result}")
    print(f"Equal: {recursive_result == iterative_result}")


def demonstrate_tail_recursion() -> None:
    print("\n--- TAIL RECURSION ---")

    def calculate_sum(
        number: int,
        accumulator: int = 0,
    ) -> int:

        if number == 0:
            return accumulator

        return calculate_sum(
            number - 1,
            accumulator + number,
        )

    print(f"Tail-recursive sum: {calculate_sum(5)}")
    print("Python does not eliminate tail-recursive frames.")


def demonstrate_recursion_limit() -> None:
    print("\n--- RECURSION LIMIT ---")

    import sys

    print(f"Current recursion limit: {sys.getrecursionlimit()}")

    def missing_base_case(number: int) -> int:
        return missing_base_case(number + 1)

    try:
        missing_base_case(0)

    except RecursionError:
        print("RecursionError caught successfully")


def demonstrate_fibonacci() -> None:
    print("\n--- RECURSIVE FIBONACCI ---")

    calls = 0

    def fibonacci(number: int) -> int:
        nonlocal calls

        calls += 1

        if number <= 1:
            return number

        return fibonacci(number - 1) + fibonacci(number - 2)

    result = fibonacci(10)

    print(f"Fibonacci(10): {result}")
    print(f"Function executions: {calls}")


def demonstrate_cache() -> None:
    print("\n--- FUNCTOOLS CACHE ---")

    calls = 0

    @cache
    def fibonacci(number: int) -> int:
        nonlocal calls

        calls += 1

        if number <= 1:
            return number

        return fibonacci(number - 1) + fibonacci(number - 2)

    print(f"Fibonacci(10): {fibonacci(10)}")
    print(f"Function executions: {calls}")
    print(f"Cache statistics: {fibonacci.cache_info()}")

    print(f"Repeated request: {fibonacci(10)}")
    print(f"Function executions: {calls}")
    print(f"Cache statistics: {fibonacci.cache_info()}")

    fibonacci.cache_clear()

    print(f"After clearing: {fibonacci.cache_info()}")


def demonstrate_lru_cache() -> None:
    print("\n--- LEAST RECENTLY USED CACHE ---")

    @lru_cache(maxsize=2)
    def square(number: int) -> int:
        print(f"Calculating square of {number}")

        return number**2

    for number in [2, 3, 2, 4, 3]:
        print(f"Result: {square(number)}")
        print(f"Cache: {square.cache_info()}")

    print(f"Parameters: {square.cache_parameters()}")


def demonstrate_cache_invalidation() -> None:
    print("\n--- CACHE INVALIDATION ---")

    configuration = {
        "api": 3,
        "database": 2,
    }

    @cache
    def get_replicas(service: str) -> int:
        return configuration[service]

    print(f"Initial replicas: {get_replicas('api')}")

    configuration["api"] = 5

    print(f"Cached replicas: {get_replicas('api')}")

    get_replicas.cache_clear()

    print(f"After invalidation: {get_replicas('api')}")


def demonstrate_cache_hashability() -> None:
    print("\n--- CACHE ARGUMENT HASHABILITY ---")

    @cache
    def calculate_total(values: tuple[int, ...]) -> int:
        return sum(values)

    print(f"Tuple result: {calculate_total((10, 20, 30))}")
    print(f"Repeated result: {calculate_total((10, 20, 30))}")

    try:
        # Intentional invalid argument for demonstration.
        calculate_total([10, 20, 30])  # type: ignore

    except TypeError as error:
        print(f"Unhashable argument: {error}")

    print(f"Cache statistics: {calculate_total.cache_info()}")


def demonstrate_cached_mutable_results() -> None:
    print("\n--- CACHED MUTABLE RESULTS ---")

    @cache
    def get_services(environment: str) -> list[str]:
        return [f"{environment}-api"]

    first = get_services("production")

    first.append("unexpected-service")

    second = get_services("production")

    print(f"First result: {first}")
    print(f"Second result: {second}")
    print(f"Same object: {first is second}")

    @cache
    def get_immutable_services(
        environment: str,
    ) -> tuple[str, ...]:

        return (f"{environment}-api",)

    immutable = get_immutable_services("production")
    independent = list(immutable)

    independent.append("additional-service")

    print(f"Cached tuple: {immutable}")
    print(f"Independent list: {independent}")


def demonstrate_reduce() -> None:
    print("\n--- FUNCTOOLS REDUCE ---")

    values = [10, 20, 30, 40]

    def add(accumulator: int, value: int) -> int:
        result = accumulator + value

        print(f"{accumulator} + {value} = {result}")

        return result

    total = reduce(add, values, 0)

    print(f"Reduced total: {total}")

    product = reduce(
        lambda accumulator, value: accumulator * value,
        [2, 3, 4],
        1,
    )

    print(f"Product: {product}")
    print(f"Built-in sum: {sum(values)}")


def demonstrate_reduce_initial_value() -> None:
    print("\n--- REDUCE INITIAL VALUE ---")

    def add(first: int, second: int) -> int:
        return first + second

    print(f"Without initial: {reduce(add, [10, 20, 30])}")

    print(f"With initial: {reduce(add, [10, 20, 30], initial=100)}")

    print(f"Empty with initial: {reduce(add, [], initial=0)}")

    try:
        reduce(add, [])

    except TypeError as error:
        print(f"Empty without initial: {error}")


def demonstrate_reduce_configuration() -> None:
    print("\n--- REDUCE CONFIGURATION LAYERS ---")

    defaults = {
        "replicas": 1,
        "timeout": 30,
        "retries": 3,
    }

    environment = {
        "replicas": 3,
        "timeout": 15,
    }

    service = {
        "retries": 5,
    }

    layers = [
        defaults,
        environment,
        service,
    ]

    merged = reduce(
        lambda current, layer: current | layer,
        layers,
        {},
    )

    print(f"Merged configuration: {merged}")
    print(f"Original defaults: {defaults}")


def demonstrate_partial() -> None:
    print("\n--- FUNCTOOLS PARTIAL ---")

    def calculate_utilization(
        used: int,
        capacity: int,
    ) -> float:

        return used / capacity * 100

    calculate_cpu = partial(
        calculate_utilization,
        capacity=800,
    )

    calculate_memory = partial(
        calculate_utilization,
        capacity=16000,
    )

    print(f"CPU: {calculate_cpu(550):.2f}%")
    print(f"Memory: {calculate_memory(12000):.2f}%")

    print(f"Original function: {calculate_cpu.func.__name__}")
    print(f"Stored arguments: {calculate_cpu.args}")
    print(f"Stored keywords: {calculate_cpu.keywords}")

    print(f"Overridden capacity: {calculate_cpu(550, capacity=1000):.2f}%")


def demonstrate_partial_positional_arguments() -> None:
    print("\n--- PARTIAL POSITIONAL ARGUMENTS ---")

    def build_endpoint(
        protocol: str,
        hostname: str,
        port: int,
    ) -> str:

        return f"{protocol}://{hostname}:{port}"

    build_https = partial(
        build_endpoint,
        "https",
    )

    build_api_endpoint = partial(
        build_https,
        "api.example.com",
    )

    print(build_https("database.example.com", 8443))
    print(build_api_endpoint(443))

    print(f"Stored arguments: {build_api_endpoint.args}")


def demonstrate_partial_placeholder() -> None:
    print("\n--- PARTIAL PLACEHOLDER ---")

    def build_endpoint(
        protocol: str,
        hostname: str,
        port: int,
    ) -> str:

        return f"{protocol}://{hostname}:{port}"

    build_secure_endpoint = partial(
        build_endpoint,
        "https",
        Placeholder,
        443,
    )

    print(build_secure_endpoint("api.example.com"))
    print(build_secure_endpoint("admin.example.com"))

    print(f"Stored arguments: {build_secure_endpoint.args}")

    try:
        build_secure_endpoint()

    except TypeError as error:
        print(f"Missing placeholder argument: {type(error).__name__}")


def demonstrate_partial_as_callback() -> None:
    print("\n--- PARTIAL AS CALLBACK ---")

    def is_above_threshold(
        value: int,
        *,
        threshold: int,
    ) -> bool:

        return value >= threshold

    warning_filter = partial(
        is_above_threshold,
        threshold=80,
    )

    critical_filter = partial(
        is_above_threshold,
        threshold=90,
    )

    measurements = [45, 85, 92, 25, 35]

    warnings_and_critical = list(filter(warning_filter, measurements))

    critical = list(filter(critical_filter, measurements))

    print(f"At least warning: {warnings_and_critical}")
    print(f"Critical: {critical}")


class Service(TypedDict):
    hostname: str
    cpu: int
    memory: int


class Group(TypedDict):
    name: str
    services: list[Service]
    children: list["Group"]


class ResourceReport(TypedDict):
    path: str
    cpu: int
    memory: int
    severity: str


class Summary(TypedDict):
    total: int
    healthy: int
    warning: int
    critical: int
    cpu_total: int
    memory_total: int


@lru_cache(maxsize=256)
def classify_resource(
    value: int,
    *,
    warning: int,
    critical: int,
) -> str:

    if not 0 <= value <= 100:
        raise ValueError(f"Invalid utilization: {value}")

    if not 0 <= warning < critical <= 100:
        raise ValueError("Invalid severity thresholds")

    if value >= critical:
        return "CRITICAL"

    if value >= warning:
        return "WARNING"

    return "HEALTHY"


def collect_reports(
    group: Group,
    *,
    warning: int,
    critical: int,
    parent_path: tuple[str, ...] = (),
) -> list[ResourceReport]:

    current_path = (
        *parent_path,
        group["name"],
    )

    reports: list[ResourceReport] = []

    classify = partial(
        classify_resource,
        warning=warning,
        critical=critical,
    )

    for service in group["services"]:
        cpu = service["cpu"]
        memory = service["memory"]

        classify(cpu)
        classify(memory)

        severity = classify(max(cpu, memory))

        reports.append(
            {
                "path": "/".join((*current_path, service["hostname"])),
                "cpu": cpu,
                "memory": memory,
                "severity": severity,
            }
        )

    for child in group["children"]:
        reports.extend(
            collect_reports(
                child,
                warning=warning,
                critical=critical,
                parent_path=current_path,
            )
        )

    return reports


def accumulate_report(
    summary: Summary,
    report: ResourceReport,
) -> Summary:

    return {
        "total": summary["total"] + 1,
        "healthy": (summary["healthy"] + int(report["severity"] == "HEALTHY")),
        "warning": (summary["warning"] + int(report["severity"] == "WARNING")),
        "critical": (summary["critical"] + int(report["severity"] == "CRITICAL")),
        "cpu_total": (summary["cpu_total"] + report["cpu"]),
        "memory_total": (summary["memory_total"] + report["memory"]),
    }


def summarize_reports(
    reports: list[ResourceReport],
) -> Summary:

    initial: Summary = {
        "total": 0,
        "healthy": 0,
        "warning": 0,
        "critical": 0,
        "cpu_total": 0,
        "memory_total": 0,
    }

    return reduce(
        accumulate_report,
        reports,
        initial,
    )


def display_summary(summary: Summary) -> None:
    total = summary["total"]

    print(f"Total services: {total}")
    print(f"Healthy: {summary['healthy']}")
    print(f"Warning: {summary['warning']}")
    print(f"Critical: {summary['critical']}")

    if total == 0:
        print("Average CPU: N/A")
        print("Average memory: N/A")
        print("Overall status: UNKNOWN")

        return

    average_cpu = summary["cpu_total"] / total
    average_memory = summary["memory_total"] / total

    if summary["critical"]:
        overall = "CRITICAL"

    elif summary["warning"]:
        overall = "WARNING"

    else:
        overall = "HEALTHY"

    print(f"Average CPU: {average_cpu:.2f}%")
    print(f"Average memory: {average_memory:.2f}%")
    print(f"Overall status: {overall}")


def demonstrate_infrastructure_engine() -> None:
    print("\n--- PRACTICAL INFRASTRUCTURE ANALYSIS ENGINE ---")

    infrastructure: Group = {
        "name": "infrastructure",
        "services": [],
        "children": [
            {
                "name": "production",
                "services": [],
                "children": [
                    {
                        "name": "application",
                        "services": [
                            {
                                "hostname": "api-01",
                                "cpu": 45,
                                "memory": 60,
                            },
                            {
                                "hostname": "api-02",
                                "cpu": 85,
                                "memory": 72,
                            },
                        ],
                        "children": [],
                    },
                    {
                        "name": "database",
                        "services": [
                            {
                                "hostname": "db-01",
                                "cpu": 92,
                                "memory": 95,
                            },
                        ],
                        "children": [],
                    },
                ],
            },
            {
                "name": "staging",
                "services": [],
                "children": [
                    {
                        "name": "application",
                        "services": [
                            {
                                "hostname": "cache-01",
                                "cpu": 25,
                                "memory": 40,
                            },
                            {
                                "hostname": "worker-01",
                                "cpu": 35,
                                "memory": 50,
                            },
                        ],
                        "children": [],
                    },
                ],
            },
        ],
    }

    classify_resource.cache_clear()

    reports = collect_reports(
        infrastructure,
        warning=80,
        critical=90,
    )

    print("\nINFRASTRUCTURE REPORT")

    for report in reports:
        print(
            f"{report['path']:45} "
            f"CPU={report['cpu']:3}% "
            f"MEM={report['memory']:3}% "
            f"{report['severity']}"
        )

    print("\nACTIONABLE SERVICES")

    actionable = sorted(
        (report for report in reports if report["severity"] != "HEALTHY"),
        key=lambda report: max(
            report["cpu"],
            report["memory"],
        ),
        reverse=True,
    )

    for report in actionable:
        print(f"{report['path']}: {report['severity']}")

    print("\nINFRASTRUCTURE SUMMARY")

    summary = summarize_reports(reports)

    display_summary(summary)

    print("\nCLASSIFICATION CACHE")

    print(classify_resource.cache_info())

    print("\nREPEATED ANALYSIS")

    repeated_reports = collect_reports(
        infrastructure,
        warning=80,
        critical=90,
    )

    print(f"Identical reports: {reports == repeated_reports}")
    print(classify_resource.cache_info())

    print("\nALTERNATIVE SEVERITY POLICY")

    alternative_reports = collect_reports(
        infrastructure,
        warning=70,
        critical=85,
    )

    display_summary(summarize_reports(alternative_reports))

    print("\nEMPTY INFRASTRUCTURE SUMMARY")

    empty_group: Group = {
        "name": "empty",
        "services": [],
        "children": [],
    }

    empty_reports = collect_reports(
        empty_group,
        warning=80,
        critical=90,
    )

    display_summary(summarize_reports(empty_reports))


def main() -> None:
    demonstrate_basic_recursion()
    demonstrate_recursive_execution()
    demonstrate_factorial()
    demonstrate_recursive_search()
    demonstrate_recursive_gcd()
    demonstrate_recursive_tree_traversal()
    demonstrate_recursive_flattening()
    demonstrate_recursive_vs_iterative()
    demonstrate_tail_recursion()
    demonstrate_recursion_limit()
    demonstrate_fibonacci()
    demonstrate_cache()
    demonstrate_lru_cache()
    demonstrate_cache_invalidation()
    demonstrate_cache_hashability()
    demonstrate_cached_mutable_results()
    demonstrate_reduce()
    demonstrate_reduce_initial_value()
    demonstrate_reduce_configuration()
    demonstrate_partial()
    demonstrate_partial_positional_arguments()
    demonstrate_partial_placeholder()
    demonstrate_partial_as_callback()
    demonstrate_infrastructure_engine()


if __name__ == "__main__":
    main()
