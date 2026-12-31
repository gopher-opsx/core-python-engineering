from copy import deepcopy


def demonstrate_dictionary_creation() -> None:
    print("\n--- DICTIONARY CREATION ---")

    empty = {}

    server = {
        "hostname": "api-01",
        "port": 8080,
        "enabled": True,
    }

    endpoint = dict(
        hostname="db-01",
        port=5432,
    )

    pairs = [
        ("api", 8080),
        ("database", 5432),
        ("cache", 6379),
    ]

    from_pairs = dict(pairs)

    services = ["api", "database", "cache"]

    default_status = dict.fromkeys(
        services,
        "UNKNOWN",
    )

    print(f"Empty dictionary: {empty}")
    print(f"Server: {server}")
    print(f"Endpoint: {endpoint}")
    print(f"From pairs: {from_pairs}")
    print(f"Default status: {default_status}")
    print(f"Object type: {type(server).__name__}")
    print(f"Number of entries: {len(server)}")


def demonstrate_key_access() -> None:
    print("\n--- KEY-BASED ACCESS ---")

    server = {
        "hostname": "api-01",
        "port": 8080,
        "enabled": True,
    }

    hostname = server["hostname"]
    port = server["port"]

    print(f"Hostname: {hostname}")
    print(f"Port: {port}")

    try:
        print(server["region"])
    except KeyError as error:
        print(f"Missing key: {error}")

    region = server.get("region")
    default_region = server.get("region", "local")

    print(f"Missing key with get: {region}")
    print(f"Missing key with default: {default_region}")
    print(f"Region inserted: {'region' in server}")


def demonstrate_insertion_and_updates() -> None:
    print("\n--- INSERTION AND UPDATES ---")

    config = {
        "hostname": "api-01",
        "port": 8080,
    }

    original_id = id(config)

    config["enabled"] = True

    print(f"After insertion: {config}")

    config["port"] = 9090

    print(f"After modification: {config}")

    config["environment"] = "production"

    print(f"After another insertion: {config}")
    print(f"Identity preserved: {id(config) == original_id}")


def demonstrate_duplicate_keys() -> None:
    print("\n--- DUPLICATE KEYS ---")

    config = dict(
        [
            ("port", 8080),
            ("hostname", "api-01"),
            ("port", 9090),
        ]
    )

    print(f"Configuration: {config}")
    print(f"Final port: {config['port']}")
    print(f"Number of entries: {len(config)}")
    print(f"Key order: {list(config)}")


def demonstrate_membership() -> None:
    print("\n--- DICTIONARY MEMBERSHIP ---")

    services = {
        "api": 8080,
        "database": 5432,
        "cache": 6379,
    }

    print(f"API key exists: {'api' in services}")
    print(f"Worker key exists: {'worker' in services}")
    print(f"8080 is a key: {8080 in services}")
    print(f"8080 is a value: {8080 in services.values()}")

    print(
        "API entry exists:",
        ("api", 8080) in services.items(),
    )


def demonstrate_dictionary_views() -> None:
    print("\n--- DICTIONARY VIEWS ---")

    services = {
        "api": 8080,
        "database": 5432,
    }

    keys = services.keys()
    values = services.values()
    items = services.items()

    keys_snapshot = list(keys)

    print(f"Keys: {keys}")
    print(f"Values: {values}")
    print(f"Items: {items}")

    services["cache"] = 6379
    services["api"] = 9090

    print(f"Updated keys view: {keys}")
    print(f"Updated values view: {values}")
    print(f"Updated items view: {items}")

    print(f"Original keys snapshot: {keys_snapshot}")


def demonstrate_dictionary_iteration() -> None:
    print("\n--- DICTIONARY ITERATION ---")

    services = {
        "api": 8080,
        "database": 5432,
        "cache": 6379,
    }

    print("Iterating over keys:")

    for service in services:
        print(f"  {service}")

    print("Iterating over values:")

    for port in services.values():
        print(f"  {port}")

    print("Iterating over key-value pairs:")

    for service, port in services.items():
        print(f"  {service}: {port}")


def demonstrate_get_and_setdefault() -> None:
    print("\n--- GET AND SETDEFAULT ---")

    config = {
        "hostname": "api-01",
        "port": 8080,
        "timeout": None,
    }

    existing_port = config.setdefault("port", 9090)

    print(f"Existing port: {existing_port}")

    retries = config.setdefault("retries", 3)

    print(f"Inserted retries: {retries}")

    region = config.get("region", "local")

    print(f"Region from get: {region}")
    print(f"Region inserted: {'region' in config}")

    timeout = config.get("timeout", 30)

    print(f"Existing None value: {timeout}")
    print(f"Final configuration: {config}")


def demonstrate_dictionary_update() -> None:
    print("\n--- DICTIONARY UPDATE ---")

    config = {
        "hostname": "api-01",
        "port": 8080,
        "timeout": 30,
    }

    overrides = {
        "port": 9090,
        "retries": 3,
    }

    update_result = config.update(overrides)

    print(f"After mapping update: {config}")
    print(f"update() return value: {update_result}")

    config.update(
        timeout=60,
        enabled=True,
    )

    print(f"After keyword update: {config}")

    config.update(
        [
            ("region", "local"),
            ("environment", "production"),
        ]
    )

    print(f"After pair update: {config}")


def demonstrate_dictionary_merging() -> None:
    print("\n--- DICTIONARY MERGING ---")

    defaults = {
        "port": 8080,
        "timeout": 30,
        "retries": 3,
    }

    overrides = {
        "port": 9090,
        "timeout": 60,
    }

    merged = defaults | overrides

    expanded = {
        **defaults,
        **overrides,
        "environment": "production",
    }

    print(f"Defaults: {defaults}")
    print(f"Overrides: {overrides}")
    print(f"Merged: {merged}")
    print(f"Expanded: {expanded}")

    mutable_config = defaults.copy()

    original_id = id(mutable_config)

    mutable_config |= overrides

    print(f"In-place merge: {mutable_config}")
    print(
        "Identity preserved:",
        id(mutable_config) == original_id,
    )


def demonstrate_removing_entries() -> None:
    print("\n--- REMOVING DICTIONARY ENTRIES ---")

    services = {
        "api": 8080,
        "database": 5432,
        "cache": 6379,
        "worker": 9000,
    }

    removed_port = services.pop("cache")

    print(f"Removed cache port: {removed_port}")
    print(f"Remaining: {services}")

    missing_port = services.pop("monitoring", None)

    print(f"Missing port with default: {missing_port}")

    last_entry = services.popitem()

    print(f"Last inserted entry: {last_entry}")
    print(f"Remaining: {services}")

    del services["database"]

    print(f"After del: {services}")

    services.clear()

    print(f"After clear: {services}")

    try:
        services.popitem()
    except KeyError as error:
        print(f"Empty dictionary error: {error}")


def demonstrate_insertion_order() -> None:
    print("\n--- DICTIONARY INSERTION ORDER ---")

    services = {
        "api": 8080,
        "database": 5432,
        "cache": 6379,
    }

    print(f"Initial order: {list(services)}")

    services["api"] = 9090

    print(f"After updating API: {list(services)}")

    del services["api"]

    services["api"] = 8080

    print(f"After removing and reinserting API: {list(services)}")

    print(f"Reverse key order: {list(reversed(services))}")


def demonstrate_hashable_keys() -> None:
    print("\n--- HASHABLE DICTIONARY KEYS ---")

    records = {
        "hostname": "api-01",
        8080: "HTTP",
        ("api-01", 8080): "CONNECTED",
        frozenset({"read", "write"}): "OPERATOR",
    }

    print(f"String key: {records['hostname']}")
    print(f"Integer key: {records[8080]}")
    print(f"Tuple key: {records[('api-01', 8080)]}")

    permissions = frozenset({"write", "read"})

    print(f"Frozen set key: {records[permissions]}")

    try:
        invalid_key = ["api-01", 8080]
        records[invalid_key] = "INVALID"
    except TypeError as error:
        print(f"Invalid key: {error}")


def demonstrate_equivalent_keys() -> None:
    print("\n--- EQUIVALENT DICTIONARY KEYS ---")

    records = {
        1: "integer",
    }

    records[True] = "boolean"
    records[1.0] = "float"

    print(f"Records: {records}")
    print(f"Number of entries: {len(records)}")

    print(f"Integer lookup: {records[1]}")
    print(f"Boolean lookup: {records[True]}")
    print(f"Float lookup: {records[1.0]}")

    print(
        "Equivalent hashes:",
        hash(1) == hash(True) == hash(1.0),
    )


def demonstrate_nested_dictionaries() -> None:
    print("\n--- NESTED DICTIONARIES ---")

    infrastructure = {
        "production": {
            "api": {
                "hostname": "api-01",
                "port": 8080,
                "replicas": 3,
            },
            "database": {
                "hostname": "db-01",
                "port": 5432,
                "replicas": 1,
            },
        },
        "staging": {
            "api": {
                "hostname": "staging-api-01",
                "port": 9080,
                "replicas": 1,
            },
        },
    }

    production_api = infrastructure["production"]["api"]

    print(f"Production API: {production_api}")

    production_api["replicas"] = 5

    print(
        "Updated production replicas:",
        infrastructure["production"]["api"]["replicas"],
    )

    print(
        "Staging API port:",
        infrastructure["staging"]["api"]["port"],
    )

    missing_service = infrastructure.get("development", {}).get("api", {})

    print(f"Missing service: {missing_service}")


def demonstrate_shallow_merging() -> None:
    print("\n--- SHALLOW DICTIONARY MERGING ---")

    defaults = {
        "network": {
            "host": "localhost",
            "port": 8080,
        },
        "replicas": 1,
    }

    overrides = {
        "network": {
            "port": 9090,
        },
    }

    merged = defaults | overrides

    print(f"Defaults: {defaults}")
    print(f"Overrides: {overrides}")
    print(f"Shallow merge: {merged}")

    print(
        "Host preserved:",
        "host" in merged["network"],
    )

    explicit_merge = {
        **defaults,
        **overrides,
        "network": {
            **defaults["network"],
            **overrides["network"],
        },
    }

    print(f"Explicit nested merge: {explicit_merge}")


def demonstrate_dictionary_copying() -> None:
    print("\n--- DICTIONARY COPYING ---")

    original = {
        "hostname": "api-01",
        "ports": [8080, 8443],
    }

    shared = original
    shallow = original.copy()
    deep = deepcopy(original)

    original["ports"].append(9090)

    print(f"Original: {original}")
    print(f"Shared: {shared}")
    print(f"Shallow copy: {shallow}")
    print(f"Deep copy: {deep}")

    print(f"Shared dictionary: {shared is original}")
    print(f"Shallow dictionary: {shallow is original}")

    print(
        "Shared nested list:",
        shallow["ports"] is original["ports"],
    )

    print(
        "Independent deep list:",
        deep["ports"] is not original["ports"],
    )


def demonstrate_fromkeys_pitfall() -> None:
    print("\n--- FROMKEYS MUTABLE VALUE PITFALL ---")

    services = ["api", "database", "cache"]

    unsafe = dict.fromkeys(services, [])

    unsafe["api"].append("started")

    print(f"Shared default lists: {unsafe}")

    print(
        "Same nested object:",
        unsafe["api"] is unsafe["database"],
    )

    safe: dict[str, list[str]] = {}

    for service in services:
        safe[service] = []

    safe["api"].append("started")

    print(f"Independent default lists: {safe}")

    print(
        "Same nested object:",
        safe["api"] is safe["database"],
    )


def demonstrate_safe_iteration() -> None:
    print("\n--- SAFE DICTIONARY ITERATION ---")

    original = {
        "api": "HEALTHY",
        "database": "CRITICAL",
        "cache": "HEALTHY",
        "worker": "WARNING",
    }

    unsafe = original.copy()

    try:
        for service, status in unsafe.items():
            if status != "HEALTHY":
                del unsafe[service]
    except RuntimeError as error:
        print(f"Iteration failed: {error}")

    print(f"Partially modified dictionary: {unsafe}")

    safe = original.copy()

    for service, status in list(safe.items()):
        if status != "HEALTHY":
            del safe[service]

    print(f"Safe removal result: {safe}")

    filtered = {}

    for service, status in original.items():
        if status == "HEALTHY":
            filtered[service] = status

    print(f"Filtered dictionary: {filtered}")
    print(f"Original: {original}")


def demonstrate_dictionary_comparison() -> None:
    print("\n--- DICTIONARY COMPARISON ---")

    first = {
        "hostname": "api-01",
        "port": 8080,
    }

    second = {
        "port": 8080,
        "hostname": "api-01",
    }

    third = {
        "hostname": "api-01",
        "port": 9090,
    }

    print(f"First equals second: {first == second}")
    print(f"First is second: {first is second}")
    print(f"First equals third: {first == third}")

    print(f"First key order: {list(first)}")
    print(f"Second key order: {list(second)}")

    try:
        print(first < second)
    except TypeError as error:
        print(f"Ordering failed: {error}")


def demonstrate_counting_and_grouping() -> None:
    print("\n--- COUNTING AND GROUPING ---")

    events = [
        ("api", "INFO"),
        ("database", "ERROR"),
        ("api", "WARNING"),
        ("cache", "INFO"),
        ("api", "ERROR"),
        ("database", "ERROR"),
    ]

    severity_counts: dict[str, int] = {}
    grouped_events: dict[str, list[str]] = {}

    for service, severity in events:
        severity_counts[severity] = severity_counts.get(severity, 0) + 1

        grouped_events.setdefault(
            service,
            [],
        ).append(severity)

    print(f"Severity counts: {severity_counts}")
    print(f"Grouped events: {grouped_events}")


def build_service_config(
    defaults: dict[str, object],
    environment: dict[str, object],
    service: dict[str, object],
) -> dict[str, object]:
    return defaults | environment | service


def validate_service_config(
    config: dict[str, object],
) -> None:
    required_keys = (
        "hostname",
        "port",
        "replicas",
        "enabled",
    )

    for key in required_keys:
        if key not in config:
            raise ValueError(f"Missing required key: {key}")

    hostname = config["hostname"]
    port = config["port"]
    replicas = config["replicas"]
    enabled = config["enabled"]

    if not isinstance(hostname, str) or not hostname.strip():
        raise ValueError("Hostname must be a non-empty string")

    if type(port) is not int or not 1 <= port <= 65535:
        raise ValueError("Port must be an integer from 1 to 65535")

    if type(replicas) is not int or replicas < 1:
        raise ValueError("Replicas must be a positive integer")

    if type(enabled) is not bool:
        raise ValueError("Enabled must be a Boolean")


def demonstrate_configuration_manager() -> None:
    print("\n--- PRACTICAL CONFIGURATION MANAGER ---")

    defaults: dict[str, object] = {
        "port": 8080,
        "replicas": 1,
        "timeout": 30,
        "retries": 3,
        "enabled": True,
    }

    environments: dict[str, dict[str, object]] = {
        "development": {
            "replicas": 1,
            "timeout": 60,
        },
        "staging": {
            "replicas": 2,
            "timeout": 45,
        },
        "production": {
            "replicas": 3,
            "timeout": 15,
            "retries": 5,
        },
    }

    services: dict[str, dict[str, object]] = {
        "api": {
            "hostname": "api-01",
            "port": 8080,
        },
        "database": {
            "hostname": "db-01",
            "port": 5432,
            "replicas": 2,
        },
        "cache": {
            "hostname": "cache-01",
            "port": 6379,
        },
        "worker": {
            "hostname": "worker-01",
            "port": 9000,
            "enabled": False,
        },
    }

    selected_environment = "production"

    environment_config = environments[selected_environment]

    final_configs: dict[str, dict[str, object]] = {}

    for service_name, service_config in services.items():
        config = build_service_config(
            defaults,
            environment_config,
            service_config,
        )

        validate_service_config(config)

        final_configs[service_name] = config

    print(f"Environment: {selected_environment}")

    print("\nCONFIGURATION PRECEDENCE")

    print("Defaults -> Environment -> Service")

    print("\nEFFECTIVE SERVICE CONFIGURATIONS")

    print("-" * 76)

    print(
        f"{'SERVICE':<12}"
        f"{'HOSTNAME':<16}"
        f"{'PORT':>8}"
        f"{'REPLICAS':>10}"
        f"{'TIMEOUT':>10}"
        f"{'RETRIES':>9}"
        f"{'ENABLED':>11}"
    )

    print("-" * 76)

    enabled_services: dict[str, dict[str, object]] = {}

    total_enabled_replicas = 0

    for service_name, config in final_configs.items():
        print(
            f"{service_name:<12}"
            f"{config['hostname']!s:<16}"
            f"{config['port']!s:>8}"
            f"{config['replicas']!s:>10}"
            f"{config['timeout']!s:>10}"
            f"{config['retries']!s:>9}"
            f"{config['enabled']!s:>11}"
        )

        if config["enabled"] is True:
            enabled_services[service_name] = config

            replicas = config["replicas"]

            if type(replicas) is int:
                total_enabled_replicas += replicas

    print("-" * 76)

    print("\nCONFIGURATION SUMMARY")

    print(f"Total services: {len(final_configs)}")
    print(f"Enabled services: {len(enabled_services)}")

    print(
        "Disabled services:",
        len(final_configs) - len(enabled_services),
    )

    print(f"Enabled replicas: {total_enabled_replicas}")
    print(f"Active service names: {list(enabled_services)}")

    print("\nVALIDATION DEMONSTRATION")

    invalid_config = final_configs["api"] | {
        "port": 70000,
    }

    try:
        validate_service_config(invalid_config)
    except ValueError as error:
        print(f"Invalid configuration rejected: {error}")

    print(
        "Original API port:",
        final_configs["api"]["port"],
    )


def main() -> None:
    demonstrate_dictionary_creation()
    demonstrate_key_access()
    demonstrate_insertion_and_updates()
    demonstrate_duplicate_keys()
    demonstrate_membership()
    demonstrate_dictionary_views()
    demonstrate_dictionary_iteration()
    demonstrate_get_and_setdefault()
    demonstrate_dictionary_update()
    demonstrate_dictionary_merging()
    demonstrate_removing_entries()
    demonstrate_insertion_order()
    demonstrate_hashable_keys()
    demonstrate_equivalent_keys()
    demonstrate_nested_dictionaries()
    demonstrate_shallow_merging()
    demonstrate_dictionary_copying()
    demonstrate_fromkeys_pitfall()
    demonstrate_safe_iteration()
    demonstrate_dictionary_comparison()
    demonstrate_counting_and_grouping()
    demonstrate_configuration_manager()


if __name__ == "__main__":
    main()
