def demonstrate_list_creation() -> None:
    print("\n--- LIST CREATION ---")

    empty_list = []
    servers = ["api-01", "api-02", "db-01"]
    numbers = [10, 20, 30, 40]
    mixed = ["api-01", 8080, True, None]

    characters = list("Python")
    generated_numbers = list(range(1, 6))

    print(f"Empty list: {empty_list}")
    print(f"Servers: {servers}")
    print(f"Numbers: {numbers}")
    print(f"Mixed types: {mixed}")
    print(f"Characters: {characters}")
    print(f"Generated numbers: {generated_numbers}")
    print(f"List type: {type(servers).__name__}")
    print(f"List length: {len(servers)}")


def demonstrate_indexing() -> None:
    print("\n--- LIST INDEXING ---")

    servers = [
        "api-01",
        "api-02",
        "db-01",
        "cache-01",
        "worker-01",
    ]

    print(f"First server: {servers[0]}")
    print(f"Second server: {servers[1]}")
    print(f"Last server: {servers[-1]}")
    print(f"Second-last server: {servers[-2]}")

    try:
        print(servers[10])
    except IndexError as error:
        print(f"Invalid index: {error}")


def demonstrate_slicing() -> None:
    print("\n--- LIST SLICING ---")

    servers = [
        "api-01",
        "api-02",
        "db-01",
        "cache-01",
        "worker-01",
    ]

    first_three = servers[:3]
    last_two = servers[-2:]
    middle = servers[1:4]
    alternate = servers[::2]
    reversed_servers = servers[::-1]
    outside_range = servers[10:20]

    print(f"Original: {servers}")
    print(f"First three: {first_three}")
    print(f"Last two: {last_two}")
    print(f"Middle: {middle}")
    print(f"Alternate elements: {alternate}")
    print(f"Reversed: {reversed_servers}")
    print(f"Outside range: {outside_range}")
    print(f"Slice is original: {first_three is servers}")


def demonstrate_element_assignment() -> None:
    print("\n--- ELEMENT ASSIGNMENT ---")

    servers = ["api-01", "api-02", "db-01"]

    original_id = id(servers)

    servers[0] = "api-primary"
    servers[-1] = "db-primary"

    print(f"Updated servers: {servers}")
    print(f"Identity preserved: {id(servers) == original_id}")


def demonstrate_slice_assignment() -> None:
    print("\n--- SLICE ASSIGNMENT ---")

    numbers = [10, 20, 30, 40, 50]

    print(f"Original: {numbers}")

    numbers[1:3] = [200, 300]

    print(f"Replace elements: {numbers}")

    numbers[1:3] = [25]

    print(f"Replace with fewer elements: {numbers}")

    numbers[1:2] = [21, 22, 23]

    print(f"Replace with more elements: {numbers}")

    numbers[2:4] = []

    print(f"Remove a slice: {numbers}")

    numbers[:] = [100, 200, 300]

    print(f"Replace all contents: {numbers}")


def demonstrate_adding_elements() -> None:
    print("\n--- ADDING ELEMENTS ---")

    services = ["api", "database"]

    append_result = services.append("cache")

    print(f"After append: {services}")
    print(f"append() return value: {append_result}")

    services.extend(["worker", "scheduler"])

    print(f"After extend: {services}")

    services.insert(1, "gateway")

    print(f"After insert: {services}")


def demonstrate_append_vs_extend() -> None:
    print("\n--- APPEND VS EXTEND ---")

    original = ["api", "database"]
    additional = ["cache", "worker"]

    appended: list[object] = original.copy()
    extended = original.copy()

    appended.append(additional)
    extended.extend(additional)

    print(f"Original: {original}")
    print(f"Using append: {appended}")
    print(f"Using extend: {extended}")
    print(f"Appended length: {len(appended)}")
    print(f"Extended length: {len(extended)}")

    characters = ["A"]
    characters.extend("BCD")

    print(f"Extending with a string: {characters}")


def demonstrate_removing_elements() -> None:
    print("\n--- REMOVING ELEMENTS ---")

    services = [
        "api",
        "database",
        "cache",
        "worker",
        "cache",
    ]

    services.remove("cache")

    print(f"After remove: {services}")

    last_service = services.pop()

    print(f"Popped last element: {last_service}")
    print(f"Remaining: {services}")

    first_service = services.pop(0)

    print(f"Popped first element: {first_service}")
    print(f"Remaining: {services}")

    del services[0]

    print(f"After del: {services}")

    services.clear()

    print(f"After clear: {services}")


def demonstrate_removal_failures() -> None:
    print("\n--- REMOVAL FAILURES ---")

    services = ["api", "database"]

    try:
        services.remove("monitoring")
    except ValueError as error:
        print(f"Remove failed: {error}")

    try:
        services.pop(10)
    except IndexError as error:
        print(f"Pop failed: {error}")

    empty: list[str] = []

    try:
        empty.pop()
    except IndexError as error:
        print(f"Empty list pop failed: {error}")

    if "database" in services:
        services.remove("database")

    print(f"Safely updated services: {services}")


def demonstrate_searching_and_counting() -> None:
    print("\n--- SEARCHING AND COUNTING ---")

    services = [
        "api",
        "database",
        "api",
        "cache",
        "api",
    ]

    first_position = services.index("api")
    next_position = services.index("api", 1)
    occurrence_count = services.count("api")

    print(f"Services: {services}")
    print(f"First API position: {first_position}")
    print(f"Next API position: {next_position}")
    print(f"API occurrences: {occurrence_count}")
    print(f"Cache exists: {'cache' in services}")
    print(f"Worker missing: {'worker' not in services}")

    try:
        services.index("monitoring")
    except ValueError as error:
        print(f"Search failed: {error}")


def demonstrate_concatenation_and_repetition() -> None:
    print("\n--- CONCATENATION AND REPETITION ---")

    frontend = ["gateway", "web"]
    backend = ["api", "database"]

    combined = frontend + backend
    repeated = ["worker"] * 3

    print(f"Frontend: {frontend}")
    print(f"Backend: {backend}")
    print(f"Combined: {combined}")
    print(f"Repeated: {repeated}")

    combined.append("monitoring")

    print(f"Modified combined list: {combined}")
    print(f"Original frontend: {frontend}")
    print(f"Original backend: {backend}")


def demonstrate_sorting() -> None:
    print("\n--- LIST SORTING ---")

    numbers = [45, 10, 80, 25, 60]

    ascending = sorted(numbers)
    descending = sorted(numbers, reverse=True)

    print(f"Original: {numbers}")
    print(f"Ascending copy: {ascending}")
    print(f"Descending copy: {descending}")

    sort_result = numbers.sort()

    print(f"In-place ascending: {numbers}")
    print(f"sort() return value: {sort_result}")

    numbers.sort(reverse=True)

    print(f"In-place descending: {numbers}")

    services = ["worker", "API", "database", "Cache"]

    print(f"Default string sorting: {sorted(services)}")
    print(
        "Case-insensitive sorting:",
        sorted(services, key=str.casefold),
    )


def demonstrate_sorting_structured_data() -> None:
    print("\n--- SORTING STRUCTURED DATA ---")

    servers = [
        {"hostname": "api-01", "cpu": 75},
        {"hostname": "db-01", "cpu": 90},
        {"hostname": "cache-01", "cpu": 25},
        {"hostname": "api-02", "cpu": 75},
    ]

    by_cpu = sorted(
        servers,
        key=lambda server: server["cpu"],
        reverse=True,
    )

    by_hostname = sorted(
        servers,
        key=lambda server: server["hostname"],
    )

    print("Sorted by CPU utilization:")

    for server in by_cpu:
        print(f"  {server['hostname']}: {server['cpu']}%")

    print("Sorted by hostname:")

    for server in by_hostname:
        print(f"  {server['hostname']}: {server['cpu']}%")

    print(f"Original order: {servers}")


def demonstrate_reversing() -> None:
    print("\n--- REVERSING LISTS ---")

    original = ["api", "database", "cache"]

    reversed_copy = original[::-1]
    reversed_iterator = reversed(original)
    reversed_from_iterator = list(reversed_iterator)

    print(f"Original: {original}")
    print(f"Reversed slice: {reversed_copy}")
    print(f"Reversed iterator result: {reversed_from_iterator}")

    reverse_result = original.reverse()

    print(f"In-place reversed: {original}")
    print(f"reverse() return value: {reverse_result}")


def demonstrate_nested_lists() -> None:
    print("\n--- NESTED LISTS ---")

    metrics = [
        [45, 60, 75],
        [30, 50, 65],
        [80, 90, 95],
    ]

    print(f"Complete matrix: {metrics}")
    print(f"First row: {metrics[0]}")
    print(f"Second row: {metrics[1]}")
    print(f"First row, third column: {metrics[0][2]}")
    print(f"Last row, last column: {metrics[-1][-1]}")

    metrics[1][2] = 70

    print(f"Updated matrix: {metrics}")
    print(f"Number of rows: {len(metrics)}")
    print(f"Columns in first row: {len(metrics[0])}")


def demonstrate_list_copying() -> None:
    print("\n--- LIST COPYING ---")

    original = ["api", "database"]

    shared = original
    copied = original.copy()
    sliced = original[:]

    shared.append("cache")
    copied.append("worker")
    sliced.append("monitoring")

    print(f"Original: {original}")
    print(f"Shared reference: {shared}")
    print(f"Method copy: {copied}")
    print(f"Slice copy: {sliced}")

    print(f"Shared identity: {original is shared}")
    print(f"Copied identity: {original is copied}")
    print(f"Sliced identity: {original is sliced}")


def demonstrate_list_comparison() -> None:
    print("\n--- LIST COMPARISON ---")

    first = [10, 20, 30]
    second = [10, 20, 30]
    third = [10, 25, 30]

    print(f"First equals second: {first == second}")
    print(f"First is second: {first is second}")
    print(f"First less than third: {first < third}")
    print(f"Third greater than first: {third > first}")
    print(f"Prefix comparison: {[10, 20] < [10, 20, 30]}")

    print(f"Different order: {[10, 20] == [20, 10]}")


def demonstrate_aggregate_operations() -> None:
    print("\n--- LIST AGGREGATE OPERATIONS ---")

    cpu_samples = [45, 60, 75, 90, 30]

    total = sum(cpu_samples)
    minimum = min(cpu_samples)
    maximum = max(cpu_samples)
    average = total / len(cpu_samples)

    print(f"CPU samples: {cpu_samples}")
    print(f"Total: {total}")
    print(f"Minimum: {minimum}%")
    print(f"Maximum: {maximum}%")
    print(f"Average: {average:.2f}%")

    print(f"Any nonzero sample: {any(cpu_samples)}")
    print(f"All samples nonzero: {all(cpu_samples)}")


def demonstrate_safe_list_processing() -> None:
    print("\n--- SAFE LIST PROCESSING ---")

    original = [10, 20, 30, 40, 50]

    unsafe = original.copy()

    for value in unsafe:
        if value < 40:
            unsafe.remove(value)

    print(f"Unsafe removal result: {unsafe}")

    safe = original.copy()

    for value in safe.copy():
        if value < 40:
            safe.remove(value)

    print(f"Iterating over a copy: {safe}")

    filtered = []

    for value in original:
        if value >= 40:
            filtered.append(value)

    print(f"Building a new list: {filtered}")
    print(f"Original remains unchanged: {original}")


def demonstrate_list_as_stack() -> None:
    print("\n--- LIST AS A STACK ---")

    deployment_tasks: list[str] = []

    deployment_tasks.append("build")
    deployment_tasks.append("test")
    deployment_tasks.append("deploy")

    print(f"Stack: {deployment_tasks}")

    while deployment_tasks:
        task = deployment_tasks.pop()

        print(f"Popped task: {task}")

    print(f"Final stack: {deployment_tasks}")


def display_inventory(
    servers: list[dict[str, object]],
) -> None:
    print("-" * 66)
    print(f"{'HOSTNAME':<16}{'ROLE':<14}{'CPU':>8}{'MEMORY':>10}{'STATUS':>18}")
    print("-" * 66)

    for server in servers:
        print(
            f"{server['hostname']!s:<16}"
            f"{server['role']!s:<14}"
            f"{server['cpu']!s:>7}%"
            f"{server['memory']!s:>9}%"
            f"{server['status']!s:>18}"
        )

    print("-" * 66)


def demonstrate_server_inventory() -> None:
    print("\n--- PRACTICAL SERVER INVENTORY ---")

    servers = [
        {
            "hostname": "api-01",
            "role": "api",
            "cpu": 45,
            "memory": 60,
            "status": "HEALTHY",
        },
        {
            "hostname": "api-02",
            "role": "api",
            "cpu": 85,
            "memory": 72,
            "status": "WARNING",
        },
        {
            "hostname": "db-01",
            "role": "database",
            "cpu": 92,
            "memory": 95,
            "status": "CRITICAL",
        },
        {
            "hostname": "cache-01",
            "role": "cache",
            "cpu": 25,
            "memory": 40,
            "status": "HEALTHY",
        },
    ]

    print("\nINITIAL INVENTORY")

    display_inventory(servers)

    new_server = {
        "hostname": "worker-01",
        "role": "worker",
        "cpu": 35,
        "memory": 50,
        "status": "HEALTHY",
    }

    servers.append(new_server)

    print("\nINVENTORY AFTER ADDING WORKER")

    display_inventory(servers)

    sorted_servers = sorted(
        servers,
        key=lambda server: server["cpu"],
        reverse=True,
    )

    print("\nINVENTORY SORTED BY CPU")

    display_inventory(sorted_servers)

    unhealthy_servers = []

    for server in servers:
        if server["status"] != "HEALTHY":
            unhealthy_servers.append(server)

    print("\nSERVERS REQUIRING ATTENTION")

    display_inventory(unhealthy_servers)

    cpu_values = []

    for server in servers:
        cpu_values.append(server["cpu"])

    average_cpu = sum(cpu_values) / len(cpu_values)

    print("\nINVENTORY SUMMARY")

    print(f"Total servers: {len(servers)}")
    print(f"Healthy servers: {len(servers) - len(unhealthy_servers)}")
    print(f"Servers requiring attention: {len(unhealthy_servers)}")
    print(f"Average CPU utilization: {average_cpu:.2f}%")
    print(f"Highest CPU utilization: {max(cpu_values)}%")
    print(f"Lowest CPU utilization: {min(cpu_values)}%")


def main() -> None:
    demonstrate_list_creation()
    demonstrate_indexing()
    demonstrate_slicing()
    demonstrate_element_assignment()
    demonstrate_slice_assignment()
    demonstrate_adding_elements()
    demonstrate_append_vs_extend()
    demonstrate_removing_elements()
    demonstrate_removal_failures()
    demonstrate_searching_and_counting()
    demonstrate_concatenation_and_repetition()
    demonstrate_sorting()
    demonstrate_sorting_structured_data()
    demonstrate_reversing()
    demonstrate_nested_lists()
    demonstrate_list_copying()
    demonstrate_list_comparison()
    demonstrate_aggregate_operations()
    demonstrate_safe_list_processing()
    demonstrate_list_as_stack()
    demonstrate_server_inventory()


if __name__ == "__main__":
    main()
