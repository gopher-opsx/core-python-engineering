from collections.abc import Iterator


def demonstrate_traditional_loop() -> None:
    print("\n--- TRADITIONAL LOOP ---")

    numbers = [1, 2, 3, 4, 5]

    squares: list[int] = []

    for number in numbers:
        squares.append(number**2)

    print(f"Original: {numbers}")
    print(f"Squares: {squares}")


def demonstrate_list_comprehension() -> None:
    print("\n--- LIST COMPREHENSION ---")

    numbers = [1, 2, 3, 4, 5]

    squares = [number**2 for number in numbers]

    print(f"Original: {numbers}")
    print(f"Squares: {squares}")


def demonstrate_transformation() -> None:
    print("\n--- COLLECTION TRANSFORMATION ---")

    services = [" API ", " Database ", " CACHE "]

    normalized = [service.strip().lower() for service in services]

    print(f"Original: {services}")
    print(f"Normalized: {normalized}")


def demonstrate_filtering() -> None:
    print("\n--- FILTERING ---")

    samples = [45, 85, 92, 25, 35]

    high_cpu = [sample for sample in samples if sample >= 80]

    print(f"Original: {samples}")
    print(f"High CPU: {high_cpu}")


def demonstrate_multiple_conditions() -> None:
    print("\n--- MULTIPLE CONDITIONS ---")

    numbers = list(range(1, 21))

    filtered = [number for number in numbers if number % 2 == 0 and number > 10]

    alternative = [number for number in numbers if number % 2 == 0 if number > 10]

    print(f"Filtered: {filtered}")
    print(f"Alternative: {alternative}")
    print(f"Equal results: {filtered == alternative}")


def demonstrate_conditional_expression() -> None:
    print("\n--- CONDITIONAL EXPRESSION ---")

    samples = [45, 85, 92, 25, 35]

    statuses = ["ALERT" if sample >= 80 else "HEALTHY" for sample in samples]

    print(f"Samples: {samples}")
    print(f"Statuses: {statuses}")


def demonstrate_filter_and_transform() -> None:
    print("\n--- FILTER AND TRANSFORM ---")

    samples = [45, 85, 92, 25, 35]

    alerts = [f"CPU utilization: {sample}%" for sample in samples if sample >= 80]

    print(f"Alerts: {alerts}")


def demonstrate_dictionary_comprehension() -> None:
    print("\n--- DICTIONARY COMPREHENSION ---")

    services = [
        ("api", 8080),
        ("database", 5432),
        ("cache", 6379),
    ]

    service_ports = {service: port for service, port in services}

    print(f"Service ports: {service_ports}")

    squares = {number: number**2 for number in range(1, 6)}

    print(f"Squares: {squares}")


def demonstrate_dictionary_filtering() -> None:
    print("\n--- DICTIONARY FILTERING ---")

    utilization = {
        "api-01": 45,
        "api-02": 85,
        "db-01": 92,
        "cache-01": 25,
    }

    alerts = {hostname: cpu for hostname, cpu in utilization.items() if cpu >= 80}

    print(f"Original: {utilization}")
    print(f"Alerts: {alerts}")


def demonstrate_dictionary_key_collisions() -> None:
    print("\n--- DICTIONARY KEY COLLISIONS ---")

    records = [
        ("api", 8080),
        ("database", 5432),
        ("api", 9090),
    ]

    service_ports = {service: port for service, port in records}

    print(f"Records: {records}")
    print(f"Result: {service_ports}")
    print(f"Unique keys: {len(service_ports)}")


def demonstrate_set_comprehension() -> None:
    print("\n--- SET COMPREHENSION ---")

    services = [
        "API",
        "database",
        "api",
        "CACHE",
        "Database",
    ]

    unique_services = {service.lower() for service in services}

    print(f"Original: {services}")
    print(f"Unique services: {sorted(unique_services)}")


def demonstrate_nested_comprehension() -> None:
    print("\n--- NESTED COMPREHENSION ---")

    environments = ["development", "production"]
    services = ["api", "database", "cache"]

    combinations = [
        (environment, service) for environment in environments for service in services
    ]

    for combination in combinations:
        print(combination)

    print(f"Total combinations: {len(combinations)}")


def demonstrate_flattening() -> None:
    print("\n--- FLATTENING COLLECTIONS ---")

    measurements = [
        [10, 20],
        [30, 40, 50],
        [60],
    ]

    flattened = [value for group in measurements for value in group]

    print(f"Original: {measurements}")
    print(f"Flattened: {flattened}")


def demonstrate_matrix_creation() -> None:
    print("\n--- MATRIX CREATION ---")

    matrix = [[0 for _ in range(3)] for _ in range(3)]

    print(f"Original matrix: {matrix}")

    matrix[0][0] = 99

    print(f"Modified matrix: {matrix}")
    print(f"Independent rows: {matrix[0] is not matrix[1]}")


def demonstrate_matrix_transposition() -> None:
    print("\n--- MATRIX TRANSPOSITION ---")

    matrix = [
        [1, 2, 3],
        [4, 5, 6],
    ]

    transposed = [[row[column] for row in matrix] for column in range(len(matrix[0]))]

    alternative = [list(column) for column in zip(*matrix, strict=True)]

    print(f"Original: {matrix}")
    print(f"Transposed: {transposed}")
    print(f"Alternative: {alternative}")
    print(f"Equal results: {transposed == alternative}")


def demonstrate_generator_expression() -> None:
    print("\n--- GENERATOR EXPRESSION ---")

    numbers = [1, 2, 3, 4, 5]

    squares = (number**2 for number in numbers)

    print(f"Object type: {type(squares).__name__}")
    print(f"First value: {next(squares)}")
    print(f"Second value: {next(squares)}")

    print(f"Remaining values: {list(squares)}")
    print(f"After exhaustion: {list(squares)}")


def demonstrate_lazy_evaluation() -> None:
    print("\n--- LAZY EVALUATION ---")

    def calculate_square(number: int) -> int:
        print(f"Calculating square of {number}")

        return number**2

    print("Creating list comprehension:")

    eager = [calculate_square(number) for number in range(1, 4)]

    print(f"List result: {eager}")

    print("\nCreating generator expression:")

    lazy = (calculate_square(number) for number in range(1, 4))

    print("Generator created")
    print("Requesting first value:")

    print(next(lazy))

    print("Consuming remaining values:")

    print(list(lazy))


def demonstrate_generator_aggregation() -> None:
    print("\n--- GENERATOR AGGREGATION ---")

    samples = [45, 85, 92, 25, 35]

    total = sum(sample for sample in samples if sample >= 80)

    has_critical = any(sample >= 90 for sample in samples)

    all_healthy = all(sample < 80 for sample in samples)

    print(f"High CPU total: {total}")
    print(f"Critical sample exists: {has_critical}")
    print(f"All samples healthy: {all_healthy}")


def demonstrate_comprehension_scope() -> None:
    print("\n--- COMPREHENSION SCOPE ---")

    number = 100

    squares = [number**2 for number in range(1, 4)]

    print(f"Squares: {squares}")
    print(f"Outer variable: {number}")

    for number in range(1, 4):
        pass

    print(f"After traditional loop: {number}")


def demonstrate_assignment_expression() -> None:
    print("\n--- ASSIGNMENT EXPRESSION ---")

    records = ["45", "85", "92", "25", "35"]

    def parse_cpu(record: str) -> int:
        print(f"Parsing: {record}")

        return int(record)

    alerts = [cpu for record in records if (cpu := parse_cpu(record)) >= 80]

    print(f"Alerts: {alerts}")
    print(f"Last assigned CPU: {cpu}")


def demonstrate_sorted_processing() -> None:
    print("\n--- SORTED COLLECTION PROCESSING ---")

    servers = [
        ("api-01", 45),
        ("db-01", 92),
        ("cache-01", 25),
        ("api-02", 85),
    ]

    alerts = sorted(
        [(hostname, cpu) for hostname, cpu in servers if cpu >= 80],
        key=lambda server: server[1],
        reverse=True,
    )

    formatted = [f"{hostname}: {cpu}%" for hostname, cpu in alerts]

    print(f"Sorted alerts: {formatted}")


def demonstrate_shallow_copy() -> None:
    print("\n--- COMPREHENSION AND SHALLOW COPYING ---")

    original = [
        ["api", 8080],
        ["database", 5432],
    ]

    shallow = [record for record in original]

    independent = [record.copy() for record in original]

    shallow[0][1] = 9090

    print(f"Original: {original}")
    print(f"Shallow: {shallow}")
    print(f"Independent: {independent}")

    print(
        "Shared nested object:",
        original[0] is shallow[0],
    )

    print(
        "Independent nested object:",
        original[0] is not independent[0],
    )


def demonstrate_readability() -> None:
    print("\n--- COMPREHENSION READABILITY ---")

    numbers = list(range(1, 11))

    concise = [number**2 for number in numbers if number % 2 == 0]

    readable: list[int] = []

    for number in numbers:
        if number % 2 != 0:
            continue

        square = number**2

        readable.append(square)

    print(f"Comprehension: {concise}")
    print(f"Traditional loop: {readable}")
    print(f"Equal results: {concise == readable}")


def generate_alert_messages(
    utilization: dict[str, int],
) -> Iterator[str]:

    return (
        f"{hostname}: CPU={cpu}%" for hostname, cpu in utilization.items() if cpu >= 80
    )


def demonstrate_generator_interface() -> None:
    print("\n--- GENERATOR INTERFACE ---")

    utilization = {
        "api-01": 45,
        "api-02": 85,
        "db-01": 92,
        "cache-01": 25,
    }

    messages = generate_alert_messages(utilization)

    for message in messages:
        print(message)


def classify_cpu(cpu: int) -> str:
    if cpu >= 90:
        return "CRITICAL"

    if cpu >= 80:
        return "WARNING"

    return "HEALTHY"


def demonstrate_inventory_processing() -> None:
    print("\n--- PRACTICAL INVENTORY PROCESSING ---")

    inventory = [
        {
            "hostname": "api-01",
            "environment": "production",
            "service": "api",
            "cpu": 45,
            "memory": 60,
            "enabled": True,
        },
        {
            "hostname": "api-02",
            "environment": "production",
            "service": "api",
            "cpu": 85,
            "memory": 72,
            "enabled": True,
        },
        {
            "hostname": "db-01",
            "environment": "production",
            "service": "database",
            "cpu": 92,
            "memory": 95,
            "enabled": True,
        },
        {
            "hostname": "cache-01",
            "environment": "staging",
            "service": "cache",
            "cpu": 25,
            "memory": 40,
            "enabled": True,
        },
        {
            "hostname": "worker-01",
            "environment": "staging",
            "service": "worker",
            "cpu": 35,
            "memory": 50,
            "enabled": False,
        },
    ]

    # Select enabled hosts.

    enabled_hosts = [host for host in inventory if host["enabled"]]

    # Select enabled production hosts.

    production_hosts = [
        host for host in enabled_hosts if host["environment"] == "production"
    ]

    # Transform host records.

    enriched_hosts = [
        {
            **host,
            "status": classify_cpu(int(host["cpu"])),
        }
        for host in enabled_hosts
    ]

    # Extract unique environment and service names.

    environments = {str(host["environment"]) for host in enriched_hosts}

    services = {str(host["service"]) for host in enriched_hosts}

    # Build a hostname-to-CPU mapping.

    cpu_by_host = {str(host["hostname"]): int(host["cpu"]) for host in enriched_hosts}

    # Select hosts requiring attention.

    alerts = sorted(
        [host for host in enriched_hosts if host["status"] != "HEALTHY"],
        key=lambda host: int(host["cpu"]),
        reverse=True,
    )

    # Calculate status counts.

    statuses = [
        "HEALTHY",
        "WARNING",
        "CRITICAL",
    ]

    summary = {
        status: sum(1 for host in enriched_hosts if host["status"] == status)
        for status in statuses
    }

    # Aggregate CPU measurements.

    total_cpu = sum(int(host["cpu"]) for host in enriched_hosts)

    average_cpu = total_cpu / len(enriched_hosts) if enriched_hosts else None

    # Group hostnames by environment.

    hosts_by_environment = {
        environment: [
            str(host["hostname"])
            for host in enriched_hosts
            if host["environment"] == environment
        ]
        for environment in sorted(environments)
    }

    # Determine overall health.

    has_critical = any(host["status"] == "CRITICAL" for host in enriched_hosts)

    all_healthy = bool(enriched_hosts) and all(
        host["status"] == "HEALTHY" for host in enriched_hosts
    )

    if has_critical:
        overall_status = "CRITICAL"

    elif summary["WARNING"]:
        overall_status = "WARNING"

    elif all_healthy:
        overall_status = "HEALTHY"

    else:
        overall_status = "UNKNOWN"

    # Display inventory report.

    print("-" * 80)

    print(
        f"{'HOSTNAME':<15}"
        f"{'ENVIRONMENT':<15}"
        f"{'SERVICE':<12}"
        f"{'CPU':>8}"
        f"{'MEMORY':>10}"
        f"{'STATUS':>15}"
    )

    print("-" * 80)

    for host in enriched_hosts:
        print(
            f"{host['hostname']:<15}"
            f"{host['environment']:<15}"
            f"{host['service']:<12}"
            f"{host['cpu']:>7}%"
            f"{host['memory']:>9}%"
            f"{host['status']:>15}"
        )

    print("-" * 80)

    print("\nHOSTS BY ENVIRONMENT")

    for environment, hostnames in hosts_by_environment.items():
        print(f"{environment}: {', '.join(hostnames)}")

    print("\nCPU LOOKUP")

    for hostname, cpu in cpu_by_host.items():
        print(f"{hostname}: {cpu}%")

    print("\nRESOURCE ALERTS")

    for position, host in enumerate(alerts, start=1):
        print(f"{position}. [{host['status']}] {host['hostname']}: CPU={host['cpu']}%")

    print("\nINVENTORY SUMMARY")

    print(f"Total hosts: {len(inventory)}")
    print(f"Enabled hosts: {len(enabled_hosts)}")

    print(f"Disabled hosts: {len(inventory) - len(enabled_hosts)}")

    print(f"Production hosts: {len(production_hosts)}")
    print(f"Environments: {sorted(environments)}")
    print(f"Services: {sorted(services)}")

    for status, count in summary.items():
        print(f"{status:<12}: {count}")

    if average_cpu is not None:
        print(f"Average CPU: {average_cpu:.2f}%")

    else:
        print("Average CPU: unavailable")

    print(f"Total alerts: {len(alerts)}")
    print(f"Overall status: {overall_status}")

    print(
        "Original inventory unchanged:",
        all("status" not in host for host in inventory),
    )


def main() -> None:
    demonstrate_traditional_loop()
    demonstrate_list_comprehension()
    demonstrate_transformation()
    demonstrate_filtering()
    demonstrate_multiple_conditions()
    demonstrate_conditional_expression()
    demonstrate_filter_and_transform()
    demonstrate_dictionary_comprehension()
    demonstrate_dictionary_filtering()
    demonstrate_dictionary_key_collisions()
    demonstrate_set_comprehension()
    demonstrate_nested_comprehension()
    demonstrate_flattening()
    demonstrate_matrix_creation()
    demonstrate_matrix_transposition()
    demonstrate_generator_expression()
    demonstrate_lazy_evaluation()
    demonstrate_generator_aggregation()
    demonstrate_comprehension_scope()
    demonstrate_assignment_expression()
    demonstrate_sorted_processing()
    demonstrate_shallow_copy()
    demonstrate_readability()
    demonstrate_generator_interface()
    demonstrate_inventory_processing()


if __name__ == "__main__":
    main()
