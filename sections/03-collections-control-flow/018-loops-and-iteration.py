from collections.abc import Iterable


def demonstrate_for_loop() -> None:
    print("\n--- FOR LOOP ---")

    services = ["api", "database", "cache"]

    for service in services:
        print(f"Checking service: {service}")


def demonstrate_string_iteration() -> None:
    print("\n--- STRING ITERATION ---")

    hostname = "api"

    for character in hostname:
        print(character)


def demonstrate_range() -> None:
    print("\n--- RANGE ---")

    print("Range with stop:")

    for number in range(5):
        print(number, end=" ")

    print("\nRange with start and stop:")

    for number in range(2, 6):
        print(number, end=" ")

    print("\nRange with step:")

    for number in range(0, 11, 2):
        print(number, end=" ")

    print("\nDescending range:")

    for number in range(5, 0, -1):
        print(number, end=" ")

    print()

    numbers = range(1_000_000)

    print(f"Range type: {type(numbers).__name__}")
    print(f"Range length: {len(numbers)}")
    print(f"First value: {numbers[0]}")
    print(f"Last value: {numbers[-1]}")


def demonstrate_while_loop() -> None:
    print("\n--- WHILE LOOP ---")

    attempts = 0
    max_attempts = 3

    while attempts < max_attempts:
        attempts += 1

        print(f"Connection attempt: {attempts}")

    print("Maximum attempts reached")


def demonstrate_accumulation() -> None:
    print("\n--- ACCUMULATION ---")

    samples = [45, 85, 92, 25, 35]

    total = 0

    for sample in samples:
        total += sample

    average = total / len(samples)

    print(f"Total: {total}")
    print(f"Average: {average:.2f}")
    print(f"Built-in sum: {sum(samples)}")


def demonstrate_enumerate() -> None:
    print("\n--- ENUMERATE ---")

    services = ["api", "database", "cache"]

    for index, service in enumerate(services):
        print(f"Index {index}: {service}")

    print("\nNumbered service inventory:")

    for position, service in enumerate(services, start=1):
        print(f"{position}. {service}")


def demonstrate_zip() -> None:
    print("\n--- ZIP ---")

    services = ["api", "database", "cache"]
    ports = [8080, 5432, 6379]
    environments = ["production", "production", "staging"]

    for service, port, environment in zip(
        services,
        ports,
        environments,
        strict=True,
    ):
        print(f"{service}: {port} ({environment})")


def demonstrate_zip_length_mismatch() -> None:
    print("\n--- ZIP LENGTH MISMATCH ---")

    services = ["api", "database", "cache"]
    ports = [8080, 5432]

    print("Default zip:")

    for service, port in zip(services, ports):
        print(f"{service}: {port}")

    print("\nStrict zip:")

    try:
        for service, port in zip(
            services,
            ports,
            strict=True,
        ):
            print(f"{service}: {port}")

    except ValueError as error:
        print(f"Validation error: {error}")


def demonstrate_dictionary_iteration() -> None:
    print("\n--- DICTIONARY ITERATION ---")

    services = {
        "api": 8080,
        "database": 5432,
        "cache": 6379,
    }

    print("Keys:")

    for service in services:
        print(service)

    print("\nValues:")

    for port in services.values():
        print(port)

    print("\nKey-value pairs:")

    for service, port in services.items():
        print(f"{service}: {port}")


def demonstrate_break() -> None:
    print("\n--- BREAK ---")

    samples = [45, 65, 95, 30, 92]

    for sample in samples:
        print(f"Checking CPU: {sample}%")

        if sample >= 90:
            print("Critical utilization detected")
            break

    print("Search completed")


def demonstrate_continue() -> None:
    print("\n--- CONTINUE ---")

    services = [
        ("api", True),
        ("database", False),
        ("cache", True),
        ("worker", False),
    ]

    for service, enabled in services:
        if not enabled:
            continue

        print(f"Processing enabled service: {service}")


def demonstrate_pass() -> None:
    print("\n--- PASS ---")

    services = ["api", "database", "cache"]

    for service in services:
        if service == "database":
            pass

        print(f"Processing: {service}")


def demonstrate_for_else() -> None:
    print("\n--- FOR ELSE ---")

    services = ["api", "database", "cache"]

    for target in ["database", "monitoring"]:
        print(f"Searching for: {target}")

        for service in services:
            if service == target:
                print(f"Found: {service}")
                break

        else:
            print(f"Service not found: {target}")


def demonstrate_while_else() -> None:
    print("\n--- WHILE ELSE ---")

    for successful_attempt in [2, None]:
        attempts = 0
        max_attempts = 3

        while attempts < max_attempts:
            attempts += 1

            print(f"Attempt: {attempts}")

            if attempts == successful_attempt:
                print("Connection established")
                break

        else:
            print("All connection attempts exhausted")

        print()


def demonstrate_nested_loops() -> None:
    print("\n--- NESTED LOOPS ---")

    environments = ["development", "production"]
    services = ["api", "database", "cache"]

    for environment in environments:
        print(f"\nEnvironment: {environment}")

        for service in services:
            print(f"  Checking {service}")


def demonstrate_nested_break() -> None:
    print("\n--- BREAK IN NESTED LOOPS ---")

    environments = {
        "development": [45, 95, 30],
        "production": [55, 92, 60],
    }

    for environment, samples in environments.items():
        print(f"Environment: {environment}")

        for sample in samples:
            print(f"  CPU: {sample}%")

            if sample >= 90:
                print("  Critical CPU detected")
                break

        print("Environment check completed")


def demonstrate_reverse_iteration() -> None:
    print("\n--- REVERSE ITERATION ---")

    deployment_steps = [
        "validate",
        "build",
        "deploy",
        "verify",
    ]

    print("Deployment order:")

    for step in deployment_steps:
        print(step)

    print("\nReverse order:")

    for step in reversed(deployment_steps):
        print(step)

    print(f"\nOriginal list: {deployment_steps}")


def demonstrate_sorted_iteration() -> None:
    print("\n--- SORTED ITERATION ---")

    servers = [
        ("api-01", 45),
        ("db-01", 92),
        ("cache-01", 25),
        ("worker-01", 85),
    ]

    for hostname, cpu in sorted(
        servers,
        key=lambda server: server[1],
        reverse=True,
    ):
        print(f"{hostname}: {cpu}%")

    print(f"Original order: {servers}")


def demonstrate_iterator_exhaustion() -> None:
    print("\n--- ITERATOR EXHAUSTION ---")

    services = ["api", "database", "cache"]

    iterator = iter(services)

    print(f"First value: {next(iterator)}")

    print("Remaining values:")

    for service in iterator:
        print(service)

    print("Iterating over exhausted iterator:")

    for service in iterator:
        print(service)

    print(f"Fallback: {next(iterator, 'EXHAUSTED')}")

    print("Iterating over original list again:")

    for service in services:
        print(service)


def demonstrate_safe_list_modification() -> None:
    print("\n--- SAFE LIST MODIFICATION ---")

    original = [10, 20, 30, 40, 50]

    unsafe = original.copy()

    for number in unsafe:
        if number < 40:
            unsafe.remove(number)

    print(f"Unsafe result: {unsafe}")

    safe = original.copy()

    for number in safe.copy():
        if number < 40:
            safe.remove(number)

    print(f"Safe result: {safe}")

    filtered: list[int] = []

    for number in original:
        if number >= 40:
            filtered.append(number)

    print(f"Filtered result: {filtered}")
    print(f"Original list: {original}")


def demonstrate_safe_dictionary_modification() -> None:
    print("\n--- SAFE DICTIONARY MODIFICATION ---")

    services = {
        "api": "HEALTHY",
        "database": "CRITICAL",
        "cache": "HEALTHY",
        "worker": "WARNING",
    }

    unsafe = services.copy()

    try:
        for service, status in unsafe.items():
            if status != "HEALTHY":
                del unsafe[service]

    except RuntimeError as error:
        print(f"Unsafe iteration: {error}")

    safe = services.copy()

    for service, status in list(safe.items()):
        if status != "HEALTHY":
            del safe[service]

    print(f"Safe result: {safe}")
    print(f"Original dictionary: {services}")


def demonstrate_sentinel_iteration() -> None:
    print("\n--- SENTINEL ITERATION ---")

    messages = iter(
        [
            "service started",
            "health check passed",
            "deployment completed",
            "STOP",
            "message after sentinel",
        ]
    )

    def read_message() -> str:
        return next(messages, "STOP")

    for message in iter(read_message, "STOP"):
        print(f"Received: {message}")

    print("Sentinel reached")
    print(f"Next unread message: {next(messages, 'EMPTY')}")


def demonstrate_iteration_over_sets() -> None:
    print("\n--- SET ITERATION ---")

    regions = {
        "eu-central",
        "us-east",
        "ap-south",
    }

    print("Deterministic sorted iteration:")

    for region in sorted(regions):
        print(region)


def calculate_average(samples: Iterable[int]) -> float:
    total = 0
    count = 0

    for sample in samples:
        total += sample
        count += 1

    if count == 0:
        raise ValueError("No samples available")

    return total / count


def demonstrate_generic_iteration() -> None:
    print("\n--- GENERIC ITERATION ---")

    list_samples = [45, 85, 92, 25, 35]
    tuple_samples = (45, 85, 92, 25, 35)
    range_samples = range(10, 51, 10)

    print(f"List average: {calculate_average(list_samples):.2f}")
    print(f"Tuple average: {calculate_average(tuple_samples):.2f}")
    print(f"Range average: {calculate_average(range_samples):.2f}")

    try:
        calculate_average([])

    except ValueError as error:
        print(f"Validation error: {error}")


def classify_utilization(value: int) -> str:
    if value >= 90:
        return "CRITICAL"

    if value >= 80:
        return "WARNING"

    return "HEALTHY"


def demonstrate_resource_monitor() -> None:
    print("\n--- PRACTICAL RESOURCE MONITOR ---")

    infrastructure = {
        "production": {
            "api-01": {
                "cpu": 45,
                "memory": 60,
                "disk": 40,
            },
            "api-02": {
                "cpu": 85,
                "memory": 72,
                "disk": 55,
            },
            "db-01": {
                "cpu": 92,
                "memory": 95,
                "disk": 85,
            },
        },
        "staging": {
            "cache-01": {
                "cpu": 25,
                "memory": 40,
                "disk": 30,
            },
            "worker-01": {
                "cpu": 35,
                "memory": 50,
                "disk": 90,
            },
        },
    }

    maintenance_hosts = {"worker-01"}

    summary = {
        "HEALTHY": 0,
        "WARNING": 0,
        "CRITICAL": 0,
    }

    severity_priority = {
        "HEALTHY": 0,
        "WARNING": 1,
        "CRITICAL": 2,
    }

    alerts: list[tuple[str, str, str, int, str]] = []

    total_hosts = 0
    monitored_hosts = 0
    skipped_hosts = 0
    total_metrics = 0
    total_cpu = 0

    print("-" * 80)

    print(
        f"{'ENVIRONMENT':<15}"
        f"{'HOSTNAME':<15}"
        f"{'CPU':>8}"
        f"{'MEMORY':>10}"
        f"{'DISK':>8}"
        f"{'STATUS':>15}"
    )

    print("-" * 80)

    for environment, hosts in infrastructure.items():
        for hostname, metrics in hosts.items():
            total_hosts += 1

            if hostname in maintenance_hosts:
                skipped_hosts += 1

                print(
                    f"{environment:<15}"
                    f"{hostname:<15}"
                    f"{'-':>8}"
                    f"{'-':>10}"
                    f"{'-':>8}"
                    f"{'MAINTENANCE':>15}"
                )

                continue

            monitored_hosts += 1
            total_cpu += metrics["cpu"]

            host_status = "HEALTHY"

            for resource, value in metrics.items():
                total_metrics += 1

                status = classify_utilization(value)

                if status != "HEALTHY":
                    alerts.append(
                        (
                            environment,
                            hostname,
                            resource,
                            value,
                            status,
                        )
                    )

                if severity_priority[status] > severity_priority[host_status]:
                    host_status = status

            summary[host_status] += 1

            print(
                f"{environment:<15}"
                f"{hostname:<15}"
                f"{metrics['cpu']:>7}%"
                f"{metrics['memory']:>9}%"
                f"{metrics['disk']:>7}%"
                f"{host_status:>15}"
            )

    print("-" * 80)

    print("\nRESOURCE ALERTS")

    for position, alert in enumerate(
        sorted(
            alerts,
            key=lambda item: (
                severity_priority[item[4]],
                item[3],
            ),
            reverse=True,
        ),
        start=1,
    ):
        environment, hostname, resource, value, status = alert

        print(f"{position}. [{status}] {environment}/{hostname}: {resource}={value}%")

    print("\nMONITORING SUMMARY")

    print(f"Total hosts: {total_hosts}")
    print(f"Monitored hosts: {monitored_hosts}")
    print(f"Skipped hosts: {skipped_hosts}")
    print(f"Evaluated metrics: {total_metrics}")

    for status, count in summary.items():
        print(f"{status:<12}: {count}")

    if monitored_hosts:
        average_cpu = total_cpu / monitored_hosts

        print(f"Average CPU: {average_cpu:.2f}%")

    else:
        print("Average CPU: unavailable")

    print(f"Total resource alerts: {len(alerts)}")

    if summary["CRITICAL"] > 0:
        overall_status = "CRITICAL"

    elif summary["WARNING"] > 0:
        overall_status = "WARNING"

    elif monitored_hosts == 0:
        overall_status = "UNKNOWN"

    else:
        overall_status = "HEALTHY"

    print(f"Overall status: {overall_status}")


def main() -> None:
    demonstrate_for_loop()
    demonstrate_string_iteration()
    demonstrate_range()
    demonstrate_while_loop()
    demonstrate_accumulation()
    demonstrate_enumerate()
    demonstrate_zip()
    demonstrate_zip_length_mismatch()
    demonstrate_dictionary_iteration()
    demonstrate_break()
    demonstrate_continue()
    demonstrate_pass()
    demonstrate_for_else()
    demonstrate_while_else()
    demonstrate_nested_loops()
    demonstrate_nested_break()
    demonstrate_reverse_iteration()
    demonstrate_sorted_iteration()
    demonstrate_iterator_exhaustion()
    demonstrate_safe_list_modification()
    demonstrate_safe_dictionary_modification()
    demonstrate_sentinel_iteration()
    demonstrate_iteration_over_sets()
    demonstrate_generic_iteration()
    demonstrate_resource_monitor()


if __name__ == "__main__":
    main()
