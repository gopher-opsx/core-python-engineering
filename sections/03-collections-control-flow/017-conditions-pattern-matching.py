from typing import Any


def demonstrate_basic_condition() -> None:
    print("\n--- BASIC CONDITION ---")

    cpu = 85

    if cpu >= 80:
        print("High CPU utilization detected")

    print("CPU check completed")


def demonstrate_if_else() -> None:
    print("\n--- IF ELSE ---")

    service_running = False

    if service_running:
        status = "AVAILABLE"
    else:
        status = "UNAVAILABLE"

    print(f"Service status: {status}")


def demonstrate_if_elif_else() -> None:
    print("\n--- IF ELIF ELSE ---")

    cpu = 92

    if cpu >= 90:
        status = "CRITICAL"
    elif cpu >= 80:
        status = "WARNING"
    elif cpu >= 60:
        status = "ELEVATED"
    else:
        status = "HEALTHY"

    print(f"CPU: {cpu}%")
    print(f"Status: {status}")


def demonstrate_condition_order() -> None:
    print("\n--- CONDITION ORDER ---")

    cpu = 95

    if cpu >= 80:
        incorrect = "WARNING"
    elif cpu >= 90:
        incorrect = "CRITICAL"
    else:
        incorrect = "HEALTHY"

    if cpu >= 90:
        correct = "CRITICAL"
    elif cpu >= 80:
        correct = "WARNING"
    else:
        correct = "HEALTHY"

    print(f"Incorrect condition order: {incorrect}")
    print(f"Correct condition order: {correct}")


def demonstrate_independent_conditions() -> None:
    print("\n--- INDEPENDENT CONDITIONS ---")

    cpu = 95
    memory = 88
    disk = 65

    alerts: list[str] = []

    if cpu >= 90:
        alerts.append("CPU_CRITICAL")

    if memory >= 80:
        alerts.append("MEMORY_WARNING")

    if disk >= 80:
        alerts.append("DISK_WARNING")

    print(f"Generated alerts: {alerts}")


def demonstrate_nested_conditions() -> None:
    print("\n--- NESTED CONDITIONS ---")

    authenticated = True
    authorized = False

    if authenticated:
        if authorized:
            result = "ACCESS_GRANTED"
        else:
            result = "ACCESS_DENIED"
    else:
        result = "AUTHENTICATION_REQUIRED"

    print(f"Authentication: {authenticated}")
    print(f"Authorization: {authorized}")
    print(f"Result: {result}")


def demonstrate_compound_conditions() -> None:
    print("\n--- COMPOUND CONDITIONS ---")

    cpu = 72
    memory = 65
    disk = 91
    maintenance_mode = False

    if cpu >= 90 or memory >= 90 or disk >= 90:
        print("Critical resource utilization")

    if cpu < 80 and memory < 80:
        print("CPU and memory are within limits")

    if not maintenance_mode:
        print("Maintenance mode is disabled")

    if 0 <= cpu <= 100:
        print("CPU measurement is valid")


def demonstrate_truthiness_conditions() -> None:
    print("\n--- TRUTHINESS CONDITIONS ---")

    services = ["api", "database"]

    errors: list[str] = []

    configuration: dict[str, Any] = {}

    timeout = None

    if services:
        print(f"Discovered services: {len(services)}")

    if not errors:
        print("No errors recorded")

    if not configuration:
        print("Configuration is empty")

    if timeout is None:
        print("Timeout is not configured")


def demonstrate_conditional_expression() -> None:
    print("\n--- CONDITIONAL EXPRESSION ---")

    cpu = 85

    status = "WARNING" if cpu >= 80 else "HEALTHY"

    service_running = True

    message = "Service is available" if service_running else "Service is unavailable"

    print(f"Status: {status}")
    print(message)


def evaluate_access(
    authenticated: bool,
    authorized: bool,
    account_active: bool,
) -> str:
    if not authenticated:
        return "AUTHENTICATION_REQUIRED"

    if not account_active:
        return "ACCOUNT_DISABLED"

    if not authorized:
        return "ACCESS_DENIED"

    return "ACCESS_GRANTED"


def demonstrate_guard_clauses() -> None:
    print("\n--- GUARD CLAUSES ---")

    scenarios = [
        (False, False, True),
        (True, True, False),
        (True, False, True),
        (True, True, True),
    ]

    for authenticated, authorized, active in scenarios:
        result = evaluate_access(
            authenticated,
            authorized,
            active,
        )

        print(
            f"Authenticated={authenticated}, "
            f"Authorized={authorized}, "
            f"Active={active}: {result}"
        )


def demonstrate_literal_matching() -> None:
    print("\n--- LITERAL PATTERN MATCHING ---")

    status_code = 404

    match status_code:
        case 200:
            message = "OK"
        case 201:
            message = "CREATED"
        case 400:
            message = "BAD_REQUEST"
        case 401:
            message = "UNAUTHORIZED"
        case 403:
            message = "FORBIDDEN"
        case 404:
            message = "NOT_FOUND"
        case 500:
            message = "INTERNAL_SERVER_ERROR"
        case _:
            message = "UNKNOWN_STATUS"

    print(f"HTTP status: {status_code}")
    print(f"Message: {message}")


def demonstrate_or_patterns() -> None:
    print("\n--- OR PATTERNS ---")

    status_code = 503

    match status_code:
        case 200 | 201 | 204:
            category = "SUCCESS"
        case 400 | 401 | 403 | 404:
            category = "CLIENT_ERROR"
        case 500 | 502 | 503 | 504:
            category = "SERVER_ERROR"
        case _:
            category = "UNKNOWN"

    print(f"HTTP status: {status_code}")
    print(f"Category: {category}")


def demonstrate_capture_patterns() -> None:
    print("\n--- CAPTURE PATTERNS ---")

    event = ("service_started", "api-01")

    match event:
        case ("service_started", hostname):
            print(f"Service started: {hostname}")

        case ("service_stopped", hostname):
            print(f"Service stopped: {hostname}")

        case _:
            print("Unknown event")


def demonstrate_sequence_patterns() -> None:
    print("\n--- SEQUENCE PATTERNS ---")

    commands = [
        ["status"],
        ["start", "api"],
        ["stop", "database"],
        ["restart", "api", "cache", "worker"],
        ["unknown", "value"],
        [],
    ]

    for command in commands:
        match command:
            case ["status"]:
                result = "Display service status"

            case ["start", service]:
                result = f"Start {service}"

            case ["stop", service]:
                result = f"Stop {service}"

            case ["restart", first, *remaining]:
                services = [first, *remaining]
                result = f"Restart {', '.join(services)}"

            case []:
                result = "Empty command"

            case _:
                result = "Unsupported command"

        print(f"{command}: {result}")


def demonstrate_mapping_patterns() -> None:
    print("\n--- MAPPING PATTERNS ---")

    events: list[dict[str, Any]] = [
        {
            "type": "deployment",
            "service": "api",
            "version": "2.1.0",
            "environment": "production",
        },
        {
            "type": "failure",
            "service": "database",
            "reason": "connection timeout",
        },
        {
            "type": "metric",
            "name": "cpu",
            "value": 92,
        },
        {
            "type": "unknown",
        },
    ]

    for event in events:
        match event:
            case {
                "type": "deployment",
                "service": service,
                "version": version,
                **metadata,
            }:
                result = f"Deploy {service} version {version}; metadata={metadata}"

            case {
                "type": "failure",
                "service": service,
                "reason": reason,
            }:
                result = f"Failure in {service}: {reason}"

            case {
                "type": "metric",
                "name": name,
                "value": value,
            }:
                result = f"Metric {name}={value}"

            case _:
                result = "Unsupported event"

        print(result)


def demonstrate_nested_patterns() -> None:
    print("\n--- NESTED PATTERNS ---")

    event = {
        "type": "resource",
        "host": {
            "name": "api-01",
            "metrics": {
                "cpu": 85,
                "memory": 70,
            },
        },
    }

    match event:
        case {
            "type": "resource",
            "host": {
                "name": hostname,
                "metrics": {
                    "cpu": cpu,
                    "memory": memory,
                },
            },
        }:
            print(f"Hostname: {hostname}")
            print(f"CPU: {cpu}%")
            print(f"Memory: {memory}%")

        case _:
            print("Invalid resource event")


def demonstrate_pattern_guards() -> None:
    print("\n--- PATTERN GUARDS ---")

    metrics = [
        ("cpu", 95),
        ("cpu", 85),
        ("cpu", 45),
        ("memory", 91),
        ("disk", 70),
        ("network", 120),
    ]

    for metric in metrics:
        match metric:
            case (name, value) if not 0 <= value <= 100:
                result = f"{name}: INVALID_VALUE"

            case (name, value) if value >= 90:
                result = f"{name}: CRITICAL"

            case (name, value) if value >= 80:
                result = f"{name}: WARNING"

            case (name, value):
                result = f"{name}: HEALTHY"

            case _:
                result = "INVALID_METRIC"

        print(result)


def demonstrate_as_patterns() -> None:
    print("\n--- AS PATTERNS ---")

    event = ("warning", "api-01", "High CPU")

    match event:
        case (
            ("warning" | "critical") as severity,
            hostname,
            message,
        ) as original_event:
            print(f"Severity: {severity}")
            print(f"Hostname: {hostname}")
            print(f"Message: {message}")
            print(f"Original event: {original_event}")

        case _:
            print("Event not matched")


def demonstrate_class_patterns() -> None:
    print("\n--- CLASS PATTERNS ---")

    values = [
        True,
        42,
        3.14,
        "production",
        None,
        ["api", "database"],
    ]

    for value in values:
        match value:
            case bool() as flag:
                result = f"Boolean: {flag}"

            case int() as number:
                result = f"Integer: {number}"

            case float() as number:
                result = f"Float: {number}"

            case str() as text:
                result = f"String: {text}"

            case None:
                result = "None value"

            case list() as items:
                result = f"List containing {len(items)} elements"

            case _:
                result = "Unsupported value"

        print(result)


def demonstrate_pattern_order() -> None:
    print("\n--- PATTERN ORDER ---")

    value = True

    match value:
        case int():
            first_result = "INTEGER"
        case bool():
            first_result = "BOOLEAN"
        case _:
            first_result = "UNKNOWN"

    match value:
        case bool():
            second_result = "BOOLEAN"
        case int():
            second_result = "INTEGER"
        case _:
            second_result = "UNKNOWN"

    print(f"Integer pattern first: {first_result}")
    print(f"Boolean pattern first: {second_result}")


def demonstrate_pattern_matching_limitations() -> None:
    print("\n--- PATTERN MATCHING LIMITATIONS ---")

    value = "api"

    match value:
        case [first, second, third]:
            result = f"Sequence: {first}, {second}, {third}"

        case str() as text:
            result = f"String: {text}"

        case _:
            result = "Unknown"

    print(result)

    event = {
        "type": "deployment",
        "service": "api",
        "version": "2.0.0",
    }

    match event:
        case {"type": "deployment", "service": service}:
            print(f"Deployment matched: {service}")

        case _:
            print("Deployment not matched")


def classify_resource(value: int | float) -> str:
    if not 0 <= value <= 100:
        return "INVALID"

    if value >= 90:
        return "CRITICAL"

    if value >= 80:
        return "WARNING"

    return "HEALTHY"


def process_event(event: Any) -> dict[str, str]:
    match event:
        case {
            "type": "metric",
            "service": str() as service,
            "resource": str() as resource,
            "value": (int() | float()) as value,
        } if not isinstance(value, bool):
            if resource not in {"cpu", "memory", "disk"}:
                return {
                    "service": service,
                    "severity": "ERROR",
                    "action": "Unsupported resource",
                }

            severity = classify_resource(value)

            match severity:
                case "CRITICAL":
                    action = f"Investigate high {resource}"

                case "WARNING":
                    action = f"Monitor {resource} utilization"

                case "INVALID":
                    severity = "ERROR"
                    action = f"Reject invalid {resource} value"

                case _:
                    action = "No action required"

            return {
                "service": service,
                "severity": severity,
                "action": action,
            }

        case {
            "type": "deployment",
            "service": str() as service,
            "status": "success",
        }:
            return {
                "service": service,
                "severity": "INFO",
                "action": "Record successful deployment",
            }

        case {
            "type": "deployment",
            "service": str() as service,
            "status": "failed",
            "reason": str() as reason,
        }:
            return {
                "service": service,
                "severity": "CRITICAL",
                "action": f"Investigate deployment: {reason}",
            }

        case {
            "type": "heartbeat",
            "service": str() as service,
            "available": True,
        }:
            return {
                "service": service,
                "severity": "HEALTHY",
                "action": "No action required",
            }

        case {
            "type": "heartbeat",
            "service": str() as service,
            "available": False,
        }:
            return {
                "service": service,
                "severity": "CRITICAL",
                "action": "Investigate unavailable service",
            }

        case _:
            return {
                "service": "unknown",
                "severity": "ERROR",
                "action": "Reject unsupported or malformed event",
            }


def demonstrate_event_processing() -> None:
    print("\n--- PRACTICAL EVENT PROCESSING ENGINE ---")

    events: list[Any] = [
        {
            "type": "metric",
            "service": "api",
            "resource": "cpu",
            "value": 95,
        },
        {
            "type": "metric",
            "service": "database",
            "resource": "memory",
            "value": 85,
        },
        {
            "type": "metric",
            "service": "cache",
            "resource": "disk",
            "value": 45,
        },
        {
            "type": "deployment",
            "service": "api",
            "status": "success",
        },
        {
            "type": "deployment",
            "service": "worker",
            "status": "failed",
            "reason": "image unavailable",
        },
        {
            "type": "heartbeat",
            "service": "database",
            "available": True,
        },
        {
            "type": "heartbeat",
            "service": "monitoring",
            "available": False,
        },
        {
            "type": "metric",
            "service": "worker",
            "resource": "cpu",
            "value": 150,
        },
        {
            "type": "metric",
            "service": "api",
            "resource": "cpu",
            "value": True,
        },
        {
            "type": "metric",
            "service": "gateway",
            "resource": "network",
            "value": 75,
        },
        {
            "type": "unknown",
        },
        "invalid event",
    ]

    results: list[dict[str, str]] = []

    summary = {
        "HEALTHY": 0,
        "INFO": 0,
        "WARNING": 0,
        "CRITICAL": 0,
        "ERROR": 0,
    }

    for event in events:
        result = process_event(event)

        results.append(result)

        severity = result["severity"]

        summary[severity] += 1

    print("-" * 90)

    print(f"{'SERVICE':<15}{'SEVERITY':<12}{'ACTION'}")

    print("-" * 90)

    for result in results:
        print(f"{result['service']:<15}{result['severity']:<12}{result['action']}")

    print("-" * 90)

    print("\nEVENT SUMMARY")

    print(f"Total events: {len(events)}")

    for severity, count in summary.items():
        print(f"{severity:<12}: {count}")

    actionable = summary["WARNING"] + summary["CRITICAL"] + summary["ERROR"]

    print(f"Actionable events: {actionable}")

    if summary["CRITICAL"] > 0:
        overall_status = "CRITICAL"
    elif summary["ERROR"] > 0:
        overall_status = "ERROR"
    elif summary["WARNING"] > 0:
        overall_status = "WARNING"
    else:
        overall_status = "HEALTHY"

    print(f"Overall status: {overall_status}")


def main() -> None:
    demonstrate_basic_condition()
    demonstrate_if_else()
    demonstrate_if_elif_else()
    demonstrate_condition_order()
    demonstrate_independent_conditions()
    demonstrate_nested_conditions()
    demonstrate_compound_conditions()
    demonstrate_truthiness_conditions()
    demonstrate_conditional_expression()
    demonstrate_guard_clauses()
    demonstrate_literal_matching()
    demonstrate_or_patterns()
    demonstrate_capture_patterns()
    demonstrate_sequence_patterns()
    demonstrate_mapping_patterns()
    demonstrate_nested_patterns()
    demonstrate_pattern_guards()
    demonstrate_as_patterns()
    demonstrate_class_patterns()
    demonstrate_pattern_order()
    demonstrate_pattern_matching_limitations()
    demonstrate_event_processing()


if __name__ == "__main__":
    main()
