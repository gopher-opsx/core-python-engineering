def demonstrate_set_creation() -> None:
    print("\n--- SET CREATION ---")

    empty = set()

    services = {"api", "database", "cache"}

    duplicates = ["api", "database", "api", "cache"]

    unique_services = set(duplicates)

    characters = set("python")

    print(f"Empty set: {empty}")
    print(f"Empty set type: {type(empty).__name__}")
    print(f"Empty braces type: {type({}).__name__}")
    print(f"Services: {sorted(services)}")
    print(f"Unique services: {sorted(unique_services)}")
    print(f"Unique characters: {sorted(characters)}")
    print(f"Number of services: {len(services)}")


def demonstrate_duplicate_elimination() -> None:
    print("\n--- DUPLICATE ELIMINATION ---")

    addresses = [
        "10.0.0.1",
        "10.0.0.2",
        "10.0.0.1",
        "10.0.0.3",
        "10.0.0.2",
    ]

    unique_addresses = set(addresses)

    print(f"Original addresses: {addresses}")
    print(f"Unique addresses: {sorted(unique_addresses)}")
    print(f"Original count: {len(addresses)}")
    print(f"Unique count: {len(unique_addresses)}")

    ordered_unique = list(dict.fromkeys(addresses))

    print(f"Order-preserving result: {ordered_unique}")


def demonstrate_membership() -> None:
    print("\n--- SET MEMBERSHIP ---")

    allowed_ports = {22, 80, 443, 8080}

    print(f"443 allowed: {443 in allowed_ports}")
    print(f"3306 allowed: {3306 in allowed_ports}")
    print(f"5432 blocked: {5432 not in allowed_ports}")


def demonstrate_adding_elements() -> None:
    print("\n--- ADDING ELEMENTS ---")

    services = {"api", "database"}

    original_id = id(services)

    services.add("cache")

    print(f"After add: {sorted(services)}")

    services.add("api")

    print(f"After duplicate add: {sorted(services)}")

    services.update(["worker", "monitoring"])

    print(f"After update: {sorted(services)}")

    services.update({"logging", "database"})

    print(f"Final services: {sorted(services)}")
    print(f"Identity preserved: {id(services) == original_id}")


def demonstrate_removing_elements() -> None:
    print("\n--- REMOVING ELEMENTS ---")

    services = {"api", "database", "cache", "worker"}

    services.remove("cache")

    print(f"After remove: {sorted(services)}")

    services.discard("worker")

    print(f"After discard: {sorted(services)}")

    services.discard("monitoring")

    print("Discarding a missing element succeeded")

    try:
        services.remove("monitoring")
    except KeyError as error:
        print(f"Remove failed: {error}")

    removed = services.pop()

    print(f"Arbitrarily removed: {removed}")
    print(f"Remaining count: {len(services)}")

    services.clear()

    print(f"After clear: {services}")

    try:
        services.pop()
    except KeyError as error:
        print(f"Empty set error: {error}")


def demonstrate_union() -> None:
    print("\n--- SET UNION ---")

    production = {"api", "database", "cache"}

    staging = {"api", "worker", "monitoring"}

    combined = production | staging

    method_result = production.union(staging)

    print(f"Production: {sorted(production)}")
    print(f"Staging: {sorted(staging)}")
    print(f"Union: {sorted(combined)}")
    print(f"Equivalent results: {combined == method_result}")


def demonstrate_intersection() -> None:
    print("\n--- SET INTERSECTION ---")

    production = {"api", "database", "cache"}

    staging = {"api", "cache", "worker"}

    common = production & staging

    method_result = production.intersection(staging)

    print(f"Common services: {sorted(common)}")
    print(f"Equivalent results: {common == method_result}")


def demonstrate_difference() -> None:
    print("\n--- SET DIFFERENCE ---")

    expected = {"api", "database", "cache", "worker"}

    running = {"api", "database", "monitoring"}

    missing = expected - running

    unexpected = running - expected

    method_result = expected.difference(running)

    print(f"Missing services: {sorted(missing)}")
    print(f"Unexpected services: {sorted(unexpected)}")
    print(f"Equivalent results: {missing == method_result}")


def demonstrate_symmetric_difference() -> None:
    print("\n--- SYMMETRIC DIFFERENCE ---")

    previous = {"api", "database", "cache"}

    current = {"api", "database", "worker"}

    changed = previous ^ current

    method_result = previous.symmetric_difference(current)

    print(f"Changed services: {sorted(changed)}")
    print(f"Equivalent results: {changed == method_result}")


def demonstrate_multiple_set_operations() -> None:
    print("\n--- MULTIPLE SET OPERATIONS ---")

    development = {"api", "database", "worker"}

    staging = {"api", "database", "cache"}

    production = {"api", "database", "monitoring"}

    all_services = development.union(staging, production)

    common_services = development.intersection(
        staging,
        production,
    )

    print(f"All services: {sorted(all_services)}")
    print(f"Common services: {sorted(common_services)}")


def demonstrate_set_relationships() -> None:
    print("\n--- SET RELATIONSHIPS ---")

    required = {"read", "write"}

    granted = {"read", "write", "execute"}

    restricted = {"delete", "admin"}

    print(f"Required subset: {required <= granted}")
    print(f"Proper subset: {required < granted}")
    print(f"Granted superset: {granted >= required}")
    print(f"Proper superset: {granted > required}")

    print(f"Subset method: {required.issubset(granted)}")
    print(f"Superset method: {granted.issuperset(required)}")

    print(f"Restricted permissions disjoint: {granted.isdisjoint(restricted)}")

    print(f"Equal set is subset: {required <= required}")
    print(f"Equal set is proper subset: {required < required}")
    print(f"Empty set is subset: {set() <= granted}")


def demonstrate_in_place_operations() -> None:
    print("\n--- IN-PLACE SET OPERATIONS ---")

    services = {"api", "database"}

    original_id = id(services)

    services |= {"cache", "worker"}

    print(f"After union: {sorted(services)}")

    services &= {"api", "cache", "worker"}

    print(f"After intersection: {sorted(services)}")

    services -= {"worker"}

    print(f"After difference: {sorted(services)}")

    services ^= {"cache", "monitoring"}

    print(f"After symmetric difference: {sorted(services)}")
    print(f"Identity preserved: {id(services) == original_id}")


def demonstrate_operator_and_method_differences() -> None:
    print("\n--- OPERATORS VERSUS METHODS ---")

    services = {"api", "database"}

    additional = ["cache", "worker"]

    combined = services.union(additional)

    print(f"Union with list: {sorted(combined)}")

    try:
        print(services | additional)
    except TypeError as error:
        print(f"Operator failed: {error}")

    converted = services | set(additional)

    print(f"Union after conversion: {sorted(converted)}")


def demonstrate_hashable_elements() -> None:
    print("\n--- HASHABLE SET ELEMENTS ---")

    endpoints = {
        ("api-01", 8080),
        ("db-01", 5432),
        ("cache-01", 6379),
    }

    print(f"Endpoints: {sorted(endpoints)}")

    print(
        "API endpoint exists:",
        ("api-01", 8080) in endpoints,
    )

    try:
        invalid_endpoint = ["api-01", 8080]
        endpoints.add(invalid_endpoint)
    except TypeError as error:
        print(f"Invalid element: {error}")

    equivalent = {1, True, 1.0}

    print(f"Equivalent numeric elements: {equivalent}")
    print(f"Number of equivalent elements: {len(equivalent)}")


def demonstrate_ordering_and_indexing() -> None:
    print("\n--- ORDERING AND INDEXING ---")

    ports = {8080, 443, 22, 80}

    print(f"Set representation: {ports}")
    print(f"Sorted ports: {sorted(ports)}")

    try:
        print(ports[0])
    except TypeError as error:
        print(f"Indexing failed: {error}")

    ordered_ports = sorted(ports)

    print(f"First sorted port: {ordered_ports[0]}")
    print(f"Last sorted port: {ordered_ports[-1]}")


def demonstrate_set_copying() -> None:
    print("\n--- SET COPYING ---")

    original = {"api", "database"}

    shared = original

    copied = original.copy()

    original.add("cache")

    print(f"Original: {sorted(original)}")
    print(f"Shared: {sorted(shared)}")
    print(f"Copied: {sorted(copied)}")

    print(f"Shared identity: {shared is original}")
    print(f"Copied identity: {copied is original}")


def demonstrate_safe_iteration() -> None:
    print("\n--- SAFE SET ITERATION ---")

    original = {22, 80, 443, 3306, 5432, 8080}

    unsafe = original.copy()

    try:
        for port in unsafe:
            if port > 1024:
                unsafe.remove(port)
    except RuntimeError as error:
        print(f"Iteration failed: {error}")

    safe = original.copy()

    for port in safe.copy():
        if port > 1024:
            safe.remove(port)

    filtered: set[int] = set()

    for port in original:
        if port <= 1024:
            filtered.add(port)

    print(f"Original: {sorted(original)}")
    print(f"Safe removal: {sorted(safe)}")
    print(f"Filtered ports: {sorted(filtered)}")


def demonstrate_frozen_sets() -> None:
    print("\n--- FROZEN SETS ---")

    permissions = frozenset({"read", "write"})

    additional = frozenset({"execute"})

    expanded = permissions | additional

    print(f"Permissions: {sorted(permissions)}")
    print(f"Object type: {type(permissions).__name__}")
    print(f"Expanded permissions: {sorted(expanded)}")
    print(f"Expanded type: {type(expanded).__name__}")

    print(f"Original permissions: {sorted(permissions)}")

    try:
        permissions.add("delete")
    except AttributeError as error:
        print(f"Mutation failed: {error}")

    mutable = set(permissions)

    mutable.add("delete")

    print(f"Mutable conversion: {sorted(mutable)}")
    print(f"Frozen original: {sorted(permissions)}")


def demonstrate_frozen_set_keys() -> None:
    print("\n--- FROZEN SETS AS DICTIONARY KEYS ---")

    roles = {
        frozenset({"read"}): "viewer",
        frozenset({"read", "write"}): "editor",
        frozenset(
            {
                "read",
                "write",
                "execute",
            }
        ): "operator",
    }

    granted = frozenset({"write", "read"})

    role = roles.get(granted, "custom")

    print(f"Granted permissions: {sorted(granted)}")
    print(f"Identified role: {role}")

    permission_groups = {
        frozenset({"read"}),
        frozenset({"read", "write"}),
        frozenset({"write", "read"}),
    }

    print(f"Unique permission groups: {len(permission_groups)}")


def demonstrate_mixed_set_types() -> None:
    print("\n--- MIXED SET TYPES ---")

    mutable = {"api", "database"}

    frozen = frozenset({"cache", "database"})

    first = mutable | frozen

    second = frozen | mutable

    print(f"Mutable-first result: {sorted(first)}")
    print(f"Mutable-first type: {type(first).__name__}")

    print(f"Frozen-first result: {sorted(second)}")
    print(f"Frozen-first type: {type(second).__name__}")

    print(f"Equal contents: {first == second}")


def audit_environment(
    expected: set[str],
    discovered: set[str],
) -> dict[str, set[str]]:
    return {
        "healthy": expected & discovered,
        "missing": expected - discovered,
        "unexpected": discovered - expected,
        "drift": expected ^ discovered,
    }


def demonstrate_environment_audit() -> None:
    print("\n--- PRACTICAL ENVIRONMENT AUDIT ---")

    expected = {
        "api",
        "database",
        "cache",
        "worker",
        "monitoring",
    }

    discovered = {
        "api",
        "database",
        "cache",
        "debug-service",
    }

    critical_services = {
        "api",
        "database",
        "monitoring",
    }

    prohibited_services = {
        "debug-service",
        "test-runner",
    }

    report = audit_environment(
        expected,
        discovered,
    )

    missing_critical = critical_services - discovered

    prohibited_running = discovered & prohibited_services

    compliant = (
        expected == discovered
        and critical_services <= discovered
        and discovered.isdisjoint(prohibited_services)
    )

    coverage = len(report["healthy"]) / len(expected) * 100 if expected else 100.0

    print(f"Expected services: {len(expected)}")
    print(f"Discovered services: {len(discovered)}")

    print("\nAUDIT RESULTS")
    print("-" * 55)

    for category, members in report.items():
        print(f"{category.upper():<15}: {sorted(members)}")

    print("-" * 55)

    print(f"Missing critical: {sorted(missing_critical)}")

    print(f"Prohibited running: {sorted(prohibited_running)}")

    print(f"Expected-service coverage: {coverage:.2f}%")
    print(f"Compliant: {compliant}")

    print("\nSIMULATED REMEDIATION")

    remediated = discovered.copy()

    remediated.update(report["missing"])

    remediated.difference_update(report["unexpected"])

    final_report = audit_environment(
        expected,
        remediated,
    )

    final_compliant = (
        remediated == expected
        and critical_services <= remediated
        and remediated.isdisjoint(prohibited_services)
    )

    print(f"Remediated services: {sorted(remediated)}")
    print(f"Remaining drift: {sorted(final_report['drift'])}")
    print(f"Final compliant: {final_compliant}")

    print(f"Original discovered services: {sorted(discovered)}")


def main() -> None:
    demonstrate_set_creation()
    demonstrate_duplicate_elimination()
    demonstrate_membership()
    demonstrate_adding_elements()
    demonstrate_removing_elements()
    demonstrate_union()
    demonstrate_intersection()
    demonstrate_difference()
    demonstrate_symmetric_difference()
    demonstrate_multiple_set_operations()
    demonstrate_set_relationships()
    demonstrate_in_place_operations()
    demonstrate_operator_and_method_differences()
    demonstrate_hashable_elements()
    demonstrate_ordering_and_indexing()
    demonstrate_set_copying()
    demonstrate_safe_iteration()
    demonstrate_frozen_sets()
    demonstrate_frozen_set_keys()
    demonstrate_mixed_set_types()
    demonstrate_environment_audit()


if __name__ == "__main__":
    main()
