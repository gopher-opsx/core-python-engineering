from collections.abc import Callable, Iterable
from math import isfinite
from typing import TypedDict


def demonstrate_single_responsibility() -> None:
    print("\n--- SINGLE RESPONSIBILITY ---")

    def calculate_utilization(
        used: float,
        capacity: float,
    ) -> float:
        return used / capacity * 100

    def classify_utilization(value: float) -> str:
        if value >= 90:
            return "CRITICAL"

        if value >= 80:
            return "WARNING"

        return "HEALTHY"

    def format_report(
        hostname: str,
        utilization: float,
        status: str,
    ) -> str:
        return f"{hostname}: {utilization:.2f}% [{status}]"

    utilization = calculate_utilization(650, 800)
    status = classify_utilization(utilization)
    report = format_report("api-01", utilization, status)

    print(report)


def demonstrate_meaningful_names() -> None:
    print("\n--- MEANINGFUL FUNCTION AND PARAMETER NAMES ---")

    def calculate_available_capacity(
        total_capacity: int,
        allocated_capacity: int,
    ) -> int:
        return total_capacity - allocated_capacity

    available = calculate_available_capacity(
        total_capacity=16000,
        allocated_capacity=12000,
    )

    print(f"Available memory: {available} MiB")


def demonstrate_pure_functions() -> None:
    print("\n--- PURE FUNCTIONS ---")

    def calculate_total(
        price: int,
        quantity: int,
    ) -> int:
        return price * quantity

    first = calculate_total(100, 5)
    second = calculate_total(100, 5)

    print(f"First result: {first}")
    print(f"Second result: {second}")
    print(f"Equal results: {first == second}")


def demonstrate_impure_functions() -> None:
    print("\n--- IMPURE FUNCTIONS AND SHARED STATE ---")

    transactions: list[int] = []

    def register_transaction(amount: int) -> int:
        transactions.append(amount)
        return sum(transactions)

    print(f"First call: {register_transaction(100)}")
    print(f"Second call: {register_transaction(100)}")
    print(f"Shared state: {transactions}")


def demonstrate_mutation_vs_transformation() -> None:
    print("\n--- MUTATION VS TRANSFORMATION ---")

    def add_service_in_place(
        services: list[str],
        service: str,
    ) -> None:
        services.append(service)

    def with_service(
        services: list[str],
        service: str,
    ) -> list[str]:
        return [*services, service]

    original = ["api", "database"]

    updated = with_service(original, "cache")

    print(f"Original: {original}")
    print(f"Transformed: {updated}")
    print(f"Same object: {original is updated}")

    add_service_in_place(original, "worker")

    print(f"After mutation: {original}")


def demonstrate_explicit_dependencies() -> None:
    print("\n--- EXPLICIT DEPENDENCIES ---")

    def calculate_utilization(
        used: float,
        capacity: float,
    ) -> float:
        return used / capacity * 100

    def classify(
        value: float,
        *,
        warning: float,
        critical: float,
    ) -> str:

        if value >= critical:
            return "CRITICAL"

        if value >= warning:
            return "WARNING"

        return "HEALTHY"

    utilization = calculate_utilization(850, 1000)

    production_status = classify(
        utilization,
        warning=70,
        critical=85,
    )

    staging_status = classify(
        utilization,
        warning=80,
        critical=95,
    )

    print(f"Utilization: {utilization:.2f}%")
    print(f"Production: {production_status}")
    print(f"Staging: {staging_status}")


def demonstrate_guard_clauses() -> None:
    print("\n--- GUARD CLAUSES ---")

    def evaluate_service(
        *,
        enabled: bool,
        available: bool,
        utilization: float,
    ) -> str:

        if not enabled:
            return "DISABLED"

        if not available:
            return "UNAVAILABLE"

        if utilization >= 90:
            return "CRITICAL"

        if utilization >= 80:
            return "WARNING"

        return "HEALTHY"

    print(
        evaluate_service(
            enabled=False,
            available=True,
            utilization=95,
        )
    )

    print(
        evaluate_service(
            enabled=True,
            available=False,
            utilization=20,
        )
    )

    print(
        evaluate_service(
            enabled=True,
            available=True,
            utilization=85,
        )
    )


def demonstrate_input_validation() -> None:
    print("\n--- INPUT VALIDATION ---")

    def calculate_utilization(
        used: float,
        capacity: float,
    ) -> float:

        if not isfinite(used) or not isfinite(capacity):
            raise ValueError("Measurements must be finite")

        if capacity <= 0:
            raise ValueError("Capacity must be positive")

        if used < 0:
            raise ValueError("Used capacity cannot be negative")

        return used / capacity * 100

    measurements = [
        (550, 800),
        (100, 0),
        (-50, 800),
        (float("nan"), 800),
        (1200, 1000),
    ]

    for used, capacity in measurements:
        try:
            result = calculate_utilization(
                used,
                capacity,
            )

            print(f"{used}/{capacity}: {result:.2f}%")

        except ValueError as error:
            print(f"Invalid measurement: {error}")


def demonstrate_consistent_return_types() -> None:
    print("\n--- CONSISTENT RETURN TYPES ---")

    def find_service(
        hostname: str,
        services: list[str],
    ) -> str | None:

        for service in services:
            if service == hostname:
                return service

        return None

    services = ["api-01", "db-01", "cache-01"]

    for hostname in ["api-01", "worker-01"]:
        result = find_service(hostname, services)

        if result is None:
            print(f"{hostname}: Not found")

        else:
            print(f"{hostname}: Found {result}")


def demonstrate_return_vs_print() -> None:
    print("\n--- RETURN VALUES VS PRINTING ---")

    def calculate_total(values: Iterable[int]) -> int:
        return sum(values)

    def display_total(total: int) -> None:
        print(f"Total: {total}")

    total = calculate_total([100, 200, 300])

    display_total(total)

    print(f"Reusable result: {total * 2}")


def demonstrate_keyword_only_configuration() -> None:
    print("\n--- KEYWORD-ONLY CONFIGURATION ---")

    def build_service_config(
        hostname: str,
        *,
        replicas: int = 1,
        timeout: int = 30,
        enabled: bool = True,
    ) -> dict[str, object]:

        return {
            "hostname": hostname,
            "replicas": replicas,
            "timeout": timeout,
            "enabled": enabled,
        }

    config = build_service_config(
        "api-01",
        replicas=3,
        timeout=15,
        enabled=True,
    )

    print(config)


def demonstrate_function_documentation() -> None:
    print("\n--- FUNCTION DOCUMENTATION ---")

    def convert_mib_to_gib(value: float) -> float:
        """Convert a non-negative finite MiB value to GiB.

        Raises:
            ValueError: If the input is negative or non-finite.
        """

        if not isfinite(value) or value < 0:
            raise ValueError("Value must be finite and non-negative")

        return value / 1024

    print(f"Memory: {convert_mib_to_gib(8192):.2f} GiB")
    print(f"Documentation: {convert_mib_to_gib.__doc__}")
    print(f"Annotations: {convert_mib_to_gib.__annotations__}")


def demonstrate_function_composition() -> None:
    print("\n--- FUNCTION COMPOSITION ---")

    def normalize_hostname(value: str) -> str:
        return value.strip().lower()

    def validate_hostname(value: str) -> str:
        if not value:
            raise ValueError("Hostname cannot be empty")

        return value

    def build_endpoint(hostname: str) -> str:
        return f"https://{hostname}:443"

    endpoint = build_endpoint(
        validate_hostname(normalize_hostname("  API.EXAMPLE.COM  "))
    )

    print(f"Endpoint: {endpoint}")


def demonstrate_processing_pipeline() -> None:
    print("\n--- FUNCTION PROCESSING PIPELINE ---")

    def strip_whitespace(value: str) -> str:
        return value.strip()

    def normalize_case(value: str) -> str:
        return value.lower()

    def replace_spaces(value: str) -> str:
        return value.replace(" ", "-")

    def process(
        value: str,
        steps: Iterable[Callable[[str], str]],
    ) -> str:

        result = value

        for step in steps:
            result = step(result)

            print(f"{step.__name__}: {result!r}")

        return result

    pipeline = [
        strip_whitespace,
        normalize_case,
        replace_spaces,
    ]

    result = process(
        "  Production API Server  ",
        pipeline,
    )

    print(f"Final result: {result}")


def demonstrate_dependency_injection() -> None:
    print("\n--- FUNCTION-BASED DEPENDENCY INJECTION ---")

    def collect_utilization(
        hostname: str,
        reader: Callable[[str], float],
    ) -> float:

        value = reader(hostname)

        if not isfinite(value) or value < 0:
            raise ValueError("Invalid utilization")

        return value

    def simulated_reader(hostname: str) -> float:
        measurements = {
            "api-01": 68.75,
            "db-01": 92.50,
        }

        return measurements[hostname]

    def test_reader(hostname: str) -> float:
        return 42.0

    simulated_result = collect_utilization(
        "api-01",
        simulated_reader,
    )

    test_result = collect_utilization(
        "api-01",
        test_reader,
    )

    print(f"Simulated measurement: {simulated_result}%")
    print(f"Test measurement: {test_result}%")


def demonstrate_separating_io_from_logic() -> None:
    print("\n--- SEPARATING I/O FROM BUSINESS LOGIC ---")

    def calculate_average(
        measurements: list[float],
    ) -> float | None:

        if not measurements:
            return None

        return sum(measurements) / len(measurements)

    def display_average(value: float | None) -> None:
        if value is None:
            print("Average: N/A")
            return

        print(f"Average: {value:.2f}%")

    measurements = [45.0, 85.0, 92.0]

    average = calculate_average(measurements)

    display_average(average)
    display_average(calculate_average([]))


def demonstrate_exception_boundaries() -> None:
    print("\n--- EXCEPTION BOUNDARIES ---")

    def parse_port(value: str) -> int:
        port = int(value)

        if not 1 <= port <= 65535:
            raise ValueError("Port must be between 1 and 65535")

        return port

    for value in ["8080", "invalid", "70000"]:
        try:
            port = parse_port(value)
            print(f"Valid port: {port}")

        except ValueError as error:
            print(f"Rejected {value!r}: {error}")


def demonstrate_testable_functions() -> None:
    print("\n--- TESTABLE FUNCTIONS ---")

    def classify_utilization(value: float) -> str:
        if value >= 90:
            return "CRITICAL"

        if value >= 80:
            return "WARNING"

        return "HEALTHY"

    test_cases = [
        (0, "HEALTHY"),
        (79.9, "HEALTHY"),
        (80, "WARNING"),
        (89.9, "WARNING"),
        (90, "CRITICAL"),
        (100, "CRITICAL"),
    ]

    passed = 0

    for value, expected in test_cases:
        actual = classify_utilization(value)

        if actual != expected:
            raise AssertionError(f"{value}: expected {expected}, got {actual}")

        passed += 1

        print(f"PASS: {value} -> {actual}")

    print(f"Tests passed: {passed}/{len(test_cases)}")


def demonstrate_refactoring() -> None:
    print("\n--- REFACTORING REPEATED LOGIC ---")

    def calculate_percentage(
        used: float,
        capacity: float,
    ) -> float:
        return used / capacity * 100

    def format_measurement(
        name: str,
        used: float,
        capacity: float,
    ) -> str:

        percentage = calculate_percentage(
            used,
            capacity,
        )

        return f"{name}: {percentage:.2f}%"

    measurements = [
        ("CPU", 550, 800),
        ("Memory", 12000, 16000),
        ("Disk", 850, 1000),
    ]

    for name, used, capacity in measurements:
        print(
            format_measurement(
                name,
                used,
                capacity,
            )
        )


# --------------------------------------------------
# Practical application: Resource Assessment Engine
# --------------------------------------------------


class ResourceMeasurement(TypedDict):
    name: str
    used: float
    capacity: float


class Service(TypedDict):
    hostname: str
    enabled: bool
    resources: list[ResourceMeasurement]


class SeverityPolicy(TypedDict):
    warning: float
    critical: float


class ResourceResult(TypedDict):
    name: str
    utilization: float | None
    status: str
    error: str | None


class ServiceResult(TypedDict):
    hostname: str
    status: str
    resources: list[ResourceResult]


class AssessmentSummary(TypedDict):
    total: int
    healthy: int
    warning: int
    critical: int
    invalid: int
    disabled: int
    unknown: int
    actionable: int
    overall: str


SEVERITY_ORDER = {
    "UNKNOWN": 0,
    "HEALTHY": 1,
    "WARNING": 2,
    "CRITICAL": 3,
    "INVALID": 4,
}


def validate_policy(policy: SeverityPolicy) -> None:
    """Validate the severity policy before processing data."""

    warning = policy["warning"]
    critical = policy["critical"]

    if not isfinite(warning) or not isfinite(critical):
        raise ValueError("Thresholds must be finite")

    if not 0 <= warning < critical <= 100:
        raise ValueError("Expected 0 <= warning < critical <= 100")


def calculate_utilization(
    used: float,
    capacity: float,
) -> float:
    """Calculate utilization from valid resource measurements.

    Utilization above 100 percent is permitted.
    """

    if not isfinite(used) or not isfinite(capacity):
        raise ValueError("Measurements must be finite")

    if capacity <= 0:
        raise ValueError("Capacity must be positive")

    if used < 0:
        raise ValueError("Used capacity cannot be negative")

    utilization = used / capacity * 100

    if not isfinite(utilization):
        raise ValueError("Calculated utilization is not finite")

    return utilization


def classify_utilization(
    utilization: float,
    policy: SeverityPolicy,
) -> str:
    """Classify a valid utilization using a validated policy."""

    if utilization >= policy["critical"]:
        return "CRITICAL"

    if utilization >= policy["warning"]:
        return "WARNING"

    return "HEALTHY"


def assess_resource(
    resource: ResourceMeasurement,
    policy: SeverityPolicy,
) -> ResourceResult:
    """Convert one resource measurement into an assessment."""

    try:
        utilization = calculate_utilization(
            resource["used"],
            resource["capacity"],
        )

    except ValueError as error:
        return {
            "name": resource["name"],
            "utilization": None,
            "status": "INVALID",
            "error": str(error),
        }

    status = classify_utilization(
        utilization,
        policy,
    )

    return {
        "name": resource["name"],
        "utilization": utilization,
        "status": status,
        "error": None,
    }


def determine_service_status(
    resources: list[ResourceResult],
) -> str:
    """Return the highest-priority resource status."""

    return max(
        (resource["status"] for resource in resources),
        key=SEVERITY_ORDER.__getitem__,
        default="UNKNOWN",
    )


def assess_service(
    service: Service,
    policy: SeverityPolicy,
) -> ServiceResult:
    """Assess an enabled service without modifying its input."""

    if not service["enabled"]:
        return {
            "hostname": service["hostname"],
            "status": "DISABLED",
            "resources": [],
        }

    resources = [assess_resource(resource, policy) for resource in service["resources"]]

    status = determine_service_status(resources)

    return {
        "hostname": service["hostname"],
        "status": status,
        "resources": resources,
    }


def assess_inventory(
    services: Iterable[Service],
    policy: SeverityPolicy,
) -> list[ServiceResult]:
    """Validate configuration and assess the inventory."""

    validate_policy(policy)

    return [assess_service(service, policy) for service in services]


def select_actionable_services(
    results: Iterable[ServiceResult],
) -> list[ServiceResult]:
    """Select and prioritize services requiring investigation."""

    actionable_statuses = {
        "WARNING",
        "CRITICAL",
        "INVALID",
    }

    return sorted(
        (result for result in results if result["status"] in actionable_statuses),
        key=lambda result: SEVERITY_ORDER[result["status"]],
        reverse=True,
    )


def determine_overall_status(
    results: list[ServiceResult],
) -> str:
    """Determine overall status, excluding disabled services."""

    return max(
        (result["status"] for result in results if result["status"] != "DISABLED"),
        key=SEVERITY_ORDER.__getitem__,
        default="UNKNOWN",
    )


def summarize_assessments(
    results: list[ServiceResult],
) -> AssessmentSummary:
    """Aggregate service assessments into a summary."""

    counts = {
        "HEALTHY": 0,
        "WARNING": 0,
        "CRITICAL": 0,
        "INVALID": 0,
        "DISABLED": 0,
        "UNKNOWN": 0,
    }

    for result in results:
        counts[result["status"]] += 1

    actionable = counts["WARNING"] + counts["CRITICAL"] + counts["INVALID"]

    return {
        "total": len(results),
        "healthy": counts["HEALTHY"],
        "warning": counts["WARNING"],
        "critical": counts["CRITICAL"],
        "invalid": counts["INVALID"],
        "disabled": counts["DISABLED"],
        "unknown": counts["UNKNOWN"],
        "actionable": actionable,
        "overall": determine_overall_status(results),
    }


def format_resource(
    resource: ResourceResult,
) -> str:
    """Convert a resource assessment into a display string."""

    utilization = resource["utilization"]

    if utilization is None:
        return (
            f"{resource['name']:8} N/A      {resource['status']} ({resource['error']})"
        )

    return f"{resource['name']:8} {utilization:7.2f}% {resource['status']}"


def display_assessments(
    results: Iterable[ServiceResult],
) -> None:
    """Display service and resource assessments."""

    for result in results:
        print(f"\n{result['hostname']} [{result['status']}]")

        for resource in result["resources"]:
            print(f"  {format_resource(resource)}")


def display_summary(summary: AssessmentSummary) -> None:
    """Display the consolidated assessment summary."""

    print(f"Total services: {summary['total']}")
    print(f"Healthy: {summary['healthy']}")
    print(f"Warning: {summary['warning']}")
    print(f"Critical: {summary['critical']}")
    print(f"Invalid: {summary['invalid']}")
    print(f"Disabled: {summary['disabled']}")
    print(f"Unknown: {summary['unknown']}")
    print(f"Actionable: {summary['actionable']}")
    print(f"Overall status: {summary['overall']}")


def build_sample_inventory() -> list[Service]:
    """Create reproducible demonstration data."""

    return [
        {
            "hostname": "api-01",
            "enabled": True,
            "resources": [
                {
                    "name": "CPU",
                    "used": 550,
                    "capacity": 800,
                },
                {
                    "name": "Memory",
                    "used": 12000,
                    "capacity": 16000,
                },
            ],
        },
        {
            "hostname": "api-02",
            "enabled": True,
            "resources": [
                {
                    "name": "CPU",
                    "used": 850,
                    "capacity": 1000,
                },
                {
                    "name": "Memory",
                    "used": 7200,
                    "capacity": 10000,
                },
            ],
        },
        {
            "hostname": "db-01",
            "enabled": True,
            "resources": [
                {
                    "name": "CPU",
                    "used": 920,
                    "capacity": 1000,
                },
                {
                    "name": "Memory",
                    "used": 9500,
                    "capacity": 10000,
                },
            ],
        },
        {
            "hostname": "cache-01",
            "enabled": True,
            "resources": [
                {
                    "name": "CPU",
                    "used": 250,
                    "capacity": 1000,
                },
                {
                    "name": "Memory",
                    "used": 4000,
                    "capacity": 10000,
                },
            ],
        },
        {
            "hostname": "worker-01",
            "enabled": True,
            "resources": [
                {
                    "name": "CPU",
                    "used": 450,
                    "capacity": 0,
                },
                {
                    "name": "Memory",
                    "used": 5000,
                    "capacity": 10000,
                },
            ],
        },
        {
            "hostname": "batch-01",
            "enabled": False,
            "resources": [],
        },
        {
            "hostname": "monitor-01",
            "enabled": True,
            "resources": [],
        },
    ]


def verify_assessment_engine() -> None:
    """Run deterministic verification checks."""

    policy: SeverityPolicy = {
        "warning": 80,
        "critical": 90,
    }

    validate_policy(policy)

    checks = [
        (
            "Utilization calculation",
            calculate_utilization(550, 800) == 68.75,
        ),
        (
            "Healthy classification",
            classify_utilization(79.9, policy) == "HEALTHY",
        ),
        (
            "Warning boundary",
            classify_utilization(80, policy) == "WARNING",
        ),
        (
            "Critical boundary",
            classify_utilization(90, policy) == "CRITICAL",
        ),
        (
            "Empty resource status",
            determine_service_status([]) == "UNKNOWN",
        ),
        (
            "Empty inventory status",
            determine_overall_status([]) == "UNKNOWN",
        ),
    ]

    for name, passed in checks:
        if not passed:
            raise AssertionError(f"Verification failed: {name}")

        print(f"PASS: {name}")

    invalid_resource: ResourceMeasurement = {
        "name": "CPU",
        "used": 100,
        "capacity": 0,
    }

    result = assess_resource(
        invalid_resource,
        policy,
    )

    if result["status"] != "INVALID":
        raise AssertionError("Invalid resource was not detected")

    print("PASS: Invalid resource detection")

    inventory = build_sample_inventory()
    original_inventory = build_sample_inventory()

    results = assess_inventory(
        inventory,
        policy,
    )

    if inventory != original_inventory:
        raise AssertionError("Assessment modified the input inventory")

    print("PASS: Input inventory remains unchanged")

    summary = summarize_assessments(results)

    expected: AssessmentSummary = {
        "total": 7,
        "healthy": 2,
        "warning": 1,
        "critical": 1,
        "invalid": 1,
        "disabled": 1,
        "unknown": 1,
        "actionable": 3,
        "overall": "INVALID",
    }

    if summary != expected:
        raise AssertionError(f"Unexpected summary: {summary}")

    print("PASS: Complete inventory summary")

    print(f"Verification checks passed: {len(checks) + 3}")


def demonstrate_resource_assessment_engine() -> None:
    print("\n--- PRACTICAL RESOURCE ASSESSMENT ENGINE ---")

    inventory = build_sample_inventory()

    production_policy: SeverityPolicy = {
        "warning": 80,
        "critical": 90,
    }

    results = assess_inventory(
        inventory,
        production_policy,
    )

    print("\nSERVICE ASSESSMENTS")

    display_assessments(results)

    print("\nACTIONABLE SERVICES")

    actionable = select_actionable_services(results)

    for service in actionable:
        print(f"{service['hostname']}: {service['status']}")

    print("\nASSESSMENT SUMMARY")

    summary = summarize_assessments(results)

    display_summary(summary)

    print("\nALTERNATIVE SEVERITY POLICY")

    strict_policy: SeverityPolicy = {
        "warning": 70,
        "critical": 85,
    }

    strict_results = assess_inventory(
        inventory,
        strict_policy,
    )

    display_summary(summarize_assessments(strict_results))

    print("\nEMPTY INVENTORY")

    empty_results = assess_inventory(
        [],
        production_policy,
    )

    display_summary(summarize_assessments(empty_results))

    print("\nINVALID POLICY")

    invalid_policy: SeverityPolicy = {
        "warning": 95,
        "critical": 80,
    }

    try:
        assess_inventory(
            inventory,
            invalid_policy,
        )

    except ValueError as error:
        print(f"Configuration rejected: {error}")

    print("\nENGINE VERIFICATION")

    verify_assessment_engine()


def main() -> None:
    demonstrate_single_responsibility()
    demonstrate_meaningful_names()
    demonstrate_pure_functions()
    demonstrate_impure_functions()
    demonstrate_mutation_vs_transformation()
    demonstrate_explicit_dependencies()
    demonstrate_guard_clauses()
    demonstrate_input_validation()
    demonstrate_consistent_return_types()
    demonstrate_return_vs_print()
    demonstrate_keyword_only_configuration()
    demonstrate_function_documentation()
    demonstrate_function_composition()
    demonstrate_processing_pipeline()
    demonstrate_dependency_injection()
    demonstrate_separating_io_from_logic()
    demonstrate_exception_boundaries()
    demonstrate_testable_functions()
    demonstrate_refactoring()
    demonstrate_resource_assessment_engine()


if __name__ == "__main__":
    main()
