def demonstrate_tuple_creation() -> None:
    print("\n--- TUPLE CREATION ---")

    empty = ()
    servers = ("api-01", "api-02", "db-01")
    endpoint = ("localhost", 8080)
    mixed = ("production", 3, True, None)

    single_element = ("api-01",)
    not_a_tuple = "api-01"

    packed = "api-01", 8080, True

    from_list = tuple(["api", "database", "cache"])
    from_string = tuple("Python")
    from_range = tuple(range(1, 6))

    print(f"Empty tuple: {empty}")
    print(f"Servers: {servers}")
    print(f"Endpoint: {endpoint}")
    print(f"Mixed types: {mixed}")

    print(f"Single element: {single_element}")
    print(f"Single element type: {type(single_element).__name__}")
    print(f"Without comma type: {type(not_a_tuple).__name__}")

    print(f"Implicit packing: {packed}")
    print(f"From list: {from_list}")
    print(f"From string: {from_string}")
    print(f"From range: {from_range}")


def demonstrate_indexing_and_slicing() -> None:
    print("\n--- INDEXING AND SLICING ---")

    servers = (
        "api-01",
        "api-02",
        "db-01",
        "cache-01",
        "worker-01",
    )

    print(f"First server: {servers[0]}")
    print(f"Last server: {servers[-1]}")
    print(f"First three: {servers[:3]}")
    print(f"Last two: {servers[-2:]}")
    print(f"Alternate elements: {servers[::2]}")
    print(f"Reversed: {servers[::-1]}")
    print(f"Length: {len(servers)}")

    try:
        print(servers[10])
    except IndexError as error:
        print(f"Invalid index: {error}")


def demonstrate_tuple_immutability() -> None:
    print("\n--- TUPLE IMMUTABILITY ---")

    endpoint = ("localhost", 8080)

    try:
        endpoint[1] = 9090
    except TypeError as error:
        print(f"Modification failed: {error}")

    updated_endpoint = (endpoint[0], 9090)

    print(f"Original endpoint: {endpoint}")
    print(f"Updated endpoint: {updated_endpoint}")
    print(f"Same object: {endpoint is updated_endpoint}")


def demonstrate_nested_mutable_objects() -> None:
    print("\n--- MUTABLE OBJECTS INSIDE TUPLES ---")

    deployment = (
        "production",
        ["api", "database"],
    )

    original_id = id(deployment)

    print(f"Before modification: {deployment}")

    deployment[1].append("cache")

    print(f"After modification: {deployment}")
    print(f"Tuple identity preserved: {id(deployment) == original_id}")

    try:
        hash(deployment)
    except TypeError as error:
        print(f"Hashing failed: {error}")


def demonstrate_tuple_operations() -> None:
    print("\n--- TUPLE OPERATIONS ---")

    frontend = ("gateway", "web")
    backend = ("api", "database")

    combined = frontend + backend
    repeated = ("worker",) * 3

    services = ("api", "database", "api", "cache")

    print(f"Combined: {combined}")
    print(f"Repeated: {repeated}")
    print(f"API count: {services.count('api')}")
    print(f"First API index: {services.index('api')}")
    print(f"Cache exists: {'cache' in services}")

    print(f"Sorted services: {sorted(services)}")
    print(f"Sorted tuple: {tuple(sorted(services))}")

    try:
        services.index("monitoring")
    except ValueError as error:
        print(f"Search failed: {error}")


def demonstrate_packing_and_unpacking() -> None:
    print("\n--- PACKING AND UNPACKING ---")

    server = ("api-01", "192.168.1.10", 8080)

    hostname, address, port = server

    print(f"Packed server: {server}")
    print(f"Hostname: {hostname}")
    print(f"Address: {address}")
    print(f"Port: {port}")

    first, second, third = [10, 20, 30]

    print(f"Unpacked list: {first}, {second}, {third}")

    protocol, version = "v1"

    print(f"Unpacked string: {protocol}, {version}")

    primary = "api-01"
    secondary = "api-02"

    primary, secondary = secondary, primary

    print(f"Swapped primary: {primary}")
    print(f"Swapped secondary: {secondary}")


def demonstrate_unpacking_failures() -> None:
    print("\n--- UNPACKING FAILURES ---")

    endpoint = ("api-01", 8080)

    try:
        hostname, port, protocol = endpoint
    except ValueError as error:
        print(f"Not enough values: {error}")

    try:
        (hostname,) = endpoint
    except ValueError as error:
        print(f"Too many values: {error}")

    hostname, port = endpoint

    print(f"Correct unpacking: {hostname}:{port}")


def demonstrate_extended_unpacking() -> None:
    print("\n--- EXTENDED UNPACKING ---")

    servers = (
        "gateway",
        "api-01",
        "api-02",
        "database",
        "cache",
    )

    first, *remaining = servers

    print(f"First: {first}")
    print(f"Remaining: {remaining}")
    print(f"Remaining type: {type(remaining).__name__}")

    *initial, last = servers

    print(f"Initial: {initial}")
    print(f"Last: {last}")

    first, *middle, last = servers

    print(f"First: {first}")
    print(f"Middle: {middle}")
    print(f"Last: {last}")

    first, *middle, last = ("api", "database")

    print(f"Empty middle: {middle}")


def demonstrate_nested_unpacking() -> None:
    print("\n--- NESTED UNPACKING ---")

    server = (
        "api-01",
        ("192.168.1.10", 8080),
        (4, 8),
    )

    hostname, (address, port), (cpu, memory) = server

    print(f"Hostname: {hostname}")
    print(f"Address: {address}")
    print(f"Port: {port}")
    print(f"CPU cores: {cpu}")
    print(f"Memory: {memory} GB")

    hostname, _, resources = server

    print(f"Selected hostname: {hostname}")
    print(f"Selected resources: {resources}")


def demonstrate_iterable_expansion() -> None:
    print("\n--- ITERABLE EXPANSION ---")

    frontend = ("gateway", "web")
    backend = ["api", "database"]

    combined = (
        *frontend,
        *backend,
        "monitoring",
    )

    expanded_list = [
        *frontend,
        *backend,
    ]

    print(f"Expanded tuple: {combined}")
    print(f"Expanded list: {expanded_list}")

    numbers = (20, 30)

    expanded_numbers = (10, *numbers, 40)

    print(f"Expanded numbers: {expanded_numbers}")


def calculate_metrics(
    samples: tuple[int, ...],
) -> tuple[int, int, float]:
    if not samples:
        raise ValueError("At least one sample is required")

    minimum = min(samples)
    maximum = max(samples)
    average = sum(samples) / len(samples)

    return minimum, maximum, average


def demonstrate_multiple_return_values() -> None:
    print("\n--- MULTIPLE RETURN VALUES ---")

    cpu_samples = (45, 60, 75, 90, 30)

    result = calculate_metrics(cpu_samples)

    print(f"Returned object: {result}")
    print(f"Return type: {type(result).__name__}")

    minimum, maximum, average = result

    print(f"Minimum CPU: {minimum}%")
    print(f"Maximum CPU: {maximum}%")
    print(f"Average CPU: {average:.2f}%")

    try:
        calculate_metrics(())
    except ValueError as error:
        print(f"Validation failed: {error}")


def demonstrate_tuple_comparison() -> None:
    print("\n--- TUPLE COMPARISON ---")

    first = (10, 20, 30)
    second = tuple([10, 20, 30])
    third = (10, 25, 30)

    print(f"First equals second: {first == second}")
    print(f"First is second: {first is second}")
    print(f"First less than third: {first < third}")
    print(f"Third greater than first: {third > first}")

    print(f"Prefix comparison: {(10, 20) < (10, 20, 30)}")
    print(f"Different order: {(10, 20) == (20, 10)}")

    current_version = (3, 14, 7)
    required_version = (3, 12, 0)

    print(f"Current version: {current_version}")
    print(f"Required version: {required_version}")
    print(f"Version supported: {current_version >= required_version}")


def demonstrate_tuple_hashability() -> None:
    print("\n--- TUPLES AS DICTIONARY KEYS ---")

    endpoint = ("api-01", 8080)

    connections = {
        ("api-01", 8080): "CONNECTED",
        ("db-01", 5432): "CONNECTED",
        ("cache-01", 6379): "DISCONNECTED",
    }

    print(f"Endpoint hashable: {isinstance(hash(endpoint), int)}")
    print(f"API connection: {connections[endpoint]}")

    lookup_key = ("cache-01", 6379)

    print(f"Cache connection: {connections[lookup_key]}")

    missing_endpoint = ("worker-01", 9000)

    print(
        "Worker connection:",
        connections.get(missing_endpoint, "UNKNOWN"),
    )


def demonstrate_tuple_conversion() -> None:
    print("\n--- TUPLE AND LIST CONVERSION ---")

    original = ("api", "database", "cache")

    mutable_services = list(original)

    mutable_services.append("monitoring")

    updated = tuple(mutable_services)

    print(f"Original tuple: {original}")
    print(f"Mutable list: {mutable_services}")
    print(f"Updated tuple: {updated}")

    nested_list = ["api", "database"]

    snapshot = tuple([nested_list])

    nested_list.append("cache")

    print(f"Nested tuple: {snapshot}")
    print(f"Nested reference shared: {snapshot[0] is nested_list}")


def demonstrate_record_unpacking() -> None:
    print("\n--- UNPACKING STRUCTURED RECORDS ---")

    servers = [
        ("api-01", 8080, "HEALTHY"),
        ("db-01", 5432, "WARNING"),
        ("cache-01", 6379, "HEALTHY"),
    ]

    for hostname, port, status in servers:
        print(f"{hostname:<12}{port:<8}{status}")


def classify_cpu(cpu: int) -> str:
    if cpu >= 90:
        return "CRITICAL"

    if cpu >= 80:
        return "WARNING"

    return "HEALTHY"


def analyze_server(
    server: tuple[str, str, int, int, int],
) -> tuple[str, int, str]:
    hostname, address, port, cpu, memory = server

    status = classify_cpu(cpu)

    return hostname, cpu, status


def demonstrate_server_health_report() -> None:
    print("\n--- PRACTICAL SERVER HEALTH REPORT ---")

    servers = (
        ("api-01", "192.168.1.10", 8080, 45, 60),
        ("api-02", "192.168.1.11", 8080, 85, 72),
        ("db-01", "192.168.1.20", 5432, 92, 95),
        ("cache-01", "192.168.1.30", 6379, 25, 40),
        ("worker-01", "192.168.1.40", 9000, 35, 50),
    )

    results: list[tuple[str, int, str]] = []

    for server in servers:
        result = analyze_server(server)
        results.append(result)

    ordered_results = sorted(
        results,
        key=lambda result: result[1],
        reverse=True,
    )

    print("-" * 46)

    print(f"{'HOSTNAME':<18}{'CPU':>10}{'STATUS':>18}")

    print("-" * 46)

    healthy_count = 0
    warning_count = 0
    critical_count = 0

    cpu_values = []

    for hostname, cpu, status in ordered_results:
        print(f"{hostname:<18}{cpu:>9}%{status:>18}")

        cpu_values.append(cpu)

        if status == "CRITICAL":
            critical_count += 1
        elif status == "WARNING":
            warning_count += 1
        else:
            healthy_count += 1

    print("-" * 46)

    minimum, maximum, average = calculate_metrics(tuple(cpu_values))

    print("\nHEALTH SUMMARY")

    print(f"Total servers: {len(servers)}")
    print(f"Healthy servers: {healthy_count}")
    print(f"Warning servers: {warning_count}")
    print(f"Critical servers: {critical_count}")
    print(f"Minimum CPU: {minimum}%")
    print(f"Maximum CPU: {maximum}%")
    print(f"Average CPU: {average:.2f}%")


def main() -> None:
    demonstrate_tuple_creation()
    demonstrate_indexing_and_slicing()
    demonstrate_tuple_immutability()
    demonstrate_nested_mutable_objects()
    demonstrate_tuple_operations()
    demonstrate_packing_and_unpacking()
    demonstrate_unpacking_failures()
    demonstrate_extended_unpacking()
    demonstrate_nested_unpacking()
    demonstrate_iterable_expansion()
    demonstrate_multiple_return_values()
    demonstrate_tuple_comparison()
    demonstrate_tuple_hashability()
    demonstrate_tuple_conversion()
    demonstrate_record_unpacking()
    demonstrate_server_health_report()


if __name__ == "__main__":
    main()
