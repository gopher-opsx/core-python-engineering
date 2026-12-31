import copy


def demonstrate_immutable_objects() -> None:
    print("\n--- IMMUTABLE OBJECTS ---")

    original_number = 100
    shared_number = original_number

    original_number += 50

    print(f"Original number: {original_number}")
    print(f"Shared number: {shared_number}")

    original_string = "Python"
    shared_string = original_string

    original_string += " Engineering"

    print(f"Original string: {original_string}")
    print(f"Shared string: {shared_string}")


def demonstrate_mutable_objects() -> None:
    print("\n--- MUTABLE OBJECTS ---")

    servers = ["api-01", "api-02"]
    original_id = id(servers)

    servers.append("api-03")
    servers[0] = "api-primary"

    print(f"Servers: {servers}")
    print(f"Identity preserved: {id(servers) == original_id}")

    configuration = {
        "environment": "development",
        "port": 8080,
    }

    configuration["environment"] = "production"
    configuration["debug"] = False

    print(f"Configuration: {configuration}")


def demonstrate_shared_references() -> None:
    print("\n--- SHARED REFERENCES ---")

    primary = ["api", "database"]
    secondary = primary

    print(f"Same object before modification: {primary is secondary}")

    secondary.append("cache")

    print(f"Primary: {primary}")
    print(f"Secondary: {secondary}")
    print(f"Same object after modification: {primary is secondary}")


def demonstrate_rebinding_vs_mutation() -> None:
    print("\n--- REBINDING VS MUTATION ---")

    primary = ["api", "database"]
    secondary = primary

    primary.append("cache")

    print(f"Primary after mutation: {primary}")
    print(f"Secondary after mutation: {secondary}")

    primary = ["worker", "scheduler"]

    print(f"Primary after rebinding: {primary}")
    print(f"Secondary after rebinding: {secondary}")
    print(f"Same object: {primary is secondary}")


def demonstrate_tuple_immutability() -> None:
    print("\n--- TUPLE IMMUTABILITY ---")

    coordinates = (10, 20, 30)

    print(f"Original tuple: {coordinates}")

    try:
        coordinates[0] = 100
    except TypeError as error:
        print(f"Modification failed: {error}")

    updated_coordinates = (100, *coordinates[1:])

    print(f"Original tuple: {coordinates}")
    print(f"Updated tuple: {updated_coordinates}")
    print(f"Same object: {coordinates is updated_coordinates}")


def demonstrate_mutable_objects_inside_tuple() -> None:
    print("\n--- MUTABLE OBJECTS INSIDE A TUPLE ---")

    deployment = (
        "production",
        ["api", "database"],
    )

    original_id = id(deployment)

    deployment[1].append("cache")

    print(f"Deployment: {deployment}")
    print(f"Tuple identity preserved: {id(deployment) == original_id}")

    try:
        hash(deployment)
    except TypeError as error:
        print(f"Hashing failed: {error}")


def demonstrate_list_copy_methods() -> None:
    print("\n--- LIST COPY METHODS ---")

    original = ["api", "database"]

    copied_with_method = original.copy()
    copied_with_slice = original[:]
    copied_with_constructor = list(original)
    copied_with_module = copy.copy(original)

    copied_with_method.append("cache")
    copied_with_slice.append("worker")
    copied_with_constructor.append("scheduler")
    copied_with_module.append("monitoring")

    print(f"Original: {original}")
    print(f"Method copy: {copied_with_method}")
    print(f"Slice copy: {copied_with_slice}")
    print(f"Constructor copy: {copied_with_constructor}")
    print(f"Module copy: {copied_with_module}")

    print(f"Method copy is original: {copied_with_method is original}")


def demonstrate_shallow_copy() -> None:
    print("\n--- SHALLOW COPY ---")

    original = {
        "environment": "production",
        "services": ["api", "database"],
        "resources": {
            "cpu": 4,
            "memory": 8,
        },
    }

    cloned = copy.copy(original)

    print(f"Same outer object: {original is cloned}")
    print(f"Same services object: {original['services'] is cloned['services']}")
    print(f"Same resources object: {original['resources'] is cloned['resources']}")

    cloned["environment"] = "staging"
    cloned["services"].append("cache")
    cloned["resources"]["cpu"] = 8

    print(f"Original: {original}")
    print(f"Shallow copy: {cloned}")


def demonstrate_deep_copy() -> None:
    print("\n--- DEEP COPY ---")

    original = {
        "environment": "production",
        "services": ["api", "database"],
        "resources": {
            "cpu": 4,
            "memory": 8,
        },
    }

    cloned = copy.deepcopy(original)

    print(f"Same outer object: {original is cloned}")
    print(f"Same services object: {original['services'] is cloned['services']}")
    print(f"Same resources object: {original['resources'] is cloned['resources']}")

    cloned["environment"] = "staging"
    cloned["services"].append("cache")
    cloned["resources"]["cpu"] = 8

    print(f"Original: {original}")
    print(f"Deep copy: {cloned}")


def demonstrate_nested_list_copying() -> None:
    print("\n--- NESTED LIST COPYING ---")

    original = [
        ["api-01", "api-02"],
        ["db-01", "db-02"],
    ]

    shallow = original.copy()
    deep = copy.deepcopy(original)

    shallow[0].append("api-03")
    deep[1].append("db-03")

    print(f"Original: {original}")
    print(f"Shallow copy: {shallow}")
    print(f"Deep copy: {deep}")

    print(f"Shared shallow row: {original[0] is shallow[0]}")
    print(f"Shared deep row: {original[0] is deep[0]}")


def demonstrate_deep_copy_shared_structure() -> None:
    print("\n--- DEEP COPY AND SHARED STRUCTURE ---")

    shared_services = ["api", "database"]

    original = {
        "primary": shared_services,
        "secondary": shared_services,
    }

    cloned = copy.deepcopy(original)

    print(
        "Original internal sharing:",
        original["primary"] is original["secondary"],
    )

    print(
        "Copied internal sharing:",
        cloned["primary"] is cloned["secondary"],
    )

    print(
        "Sharing between original and copy:",
        original["primary"] is cloned["primary"],
    )

    cloned["primary"].append("cache")

    print(f"Original: {original}")
    print(f"Deep copy: {cloned}")


def demonstrate_circular_references() -> None:
    print("\n--- CIRCULAR REFERENCES ---")

    original = []
    original.append(original)

    cloned = copy.deepcopy(original)

    print(f"Original: {original}")
    print(f"Deep copy: {cloned}")

    print(f"Original references itself: {original[0] is original}")
    print(f"Copy references itself: {cloned[0] is cloned}")
    print(f"Copy is original: {cloned is original}")


def demonstrate_repeated_list_references() -> None:
    print("\n--- REPEATED LIST REFERENCES ---")

    incorrect_grid = [[0] * 3] * 3

    incorrect_grid[0][0] = 1

    print(f"Shared-row grid: {incorrect_grid}")
    print(f"Rows share an object: {incorrect_grid[0] is incorrect_grid[1]}")

    correct_grid = [[0] * 3 for _ in range(3)]

    correct_grid[0][0] = 1

    print(f"Independent-row grid: {correct_grid}")
    print(f"Rows share an object: {correct_grid[0] is correct_grid[1]}")


def modify_configuration(configuration: dict[str, object]) -> None:
    configuration["environment"] = "production"
    configuration["debug"] = False


def create_modified_configuration(
    configuration: dict[str, object],
) -> dict[str, object]:
    updated = configuration.copy()

    updated["environment"] = "production"
    updated["debug"] = False

    return updated


def demonstrate_function_argument_mutation() -> None:
    print("\n--- FUNCTION ARGUMENT MUTATION ---")

    configuration: dict[str, object] = {
        "environment": "development",
        "debug": True,
    }

    print(f"Before function call: {configuration}")

    modify_configuration(configuration)

    print(f"After function call: {configuration}")

    original: dict[str, object] = {
        "environment": "development",
        "debug": True,
    }

    updated = create_modified_configuration(original)

    print(f"Original configuration: {original}")
    print(f"Returned configuration: {updated}")
    print(f"Same object: {original is updated}")


def demonstrate_hashability() -> None:
    print("\n--- MUTABILITY AND HASHABILITY ---")

    hostname = "api-01"
    port = 8080
    endpoint = ("api-01", 8080)

    print(f"String is hashable: {isinstance(hash(hostname), int)}")
    print(f"Integer is hashable: {isinstance(hash(port), int)}")
    print(f"Tuple is hashable: {isinstance(hash(endpoint), int)}")

    servers = ["api-01", "api-02"]

    try:
        hash(servers)
    except TypeError as error:
        print(f"List hashing failed: {error}")

    immutable_services = frozenset({"api", "database"})

    print(
        "Frozen set is hashable:",
        isinstance(hash(immutable_services), int),
    )

    connections = {
        endpoint: "CONNECTED",
    }

    print(f"Connection status: {connections[endpoint]}")


def demonstrate_immutable_collection_operations() -> None:
    print("\n--- IMMUTABLE COLLECTION OPERATIONS ---")

    original = frozenset({"api", "database"})
    updated = original | frozenset({"cache"})

    print(f"Original services: {sorted(original)}")
    print(f"Updated services: {sorted(updated)}")
    print(f"Same object: {original is updated}")

    original_bytes = b"ABC"
    mutable_bytes = bytearray(original_bytes)

    mutable_bytes[0] = 90

    print(f"Original bytes: {original_bytes}")
    print(f"Mutable bytes: {mutable_bytes}")


def create_environment_configuration(
    template: dict,
    environment: str,
    hostname: str,
    replicas: int,
    cpu: int,
    memory_gb: int,
) -> dict:
    configuration = copy.deepcopy(template)

    configuration["environment"] = environment
    configuration["application"]["hostname"] = hostname
    configuration["application"]["replicas"] = replicas
    configuration["resources"]["cpu"] = cpu
    configuration["resources"]["memory_gb"] = memory_gb

    return configuration


def display_configuration(configuration: dict) -> None:
    separator = "-" * 48

    print(separator)
    print(f"{'DEPLOYMENT CONFIGURATION':^48}")
    print(separator)

    print(f"{'Environment':<24}{configuration['environment']:>24}")
    print(f"{'Hostname':<24}{configuration['application']['hostname']:>24}")
    print(f"{'Replicas':<24}{configuration['application']['replicas']:>24}")
    print(f"{'CPU':<24}{configuration['resources']['cpu']:>24}")
    print(f"{'Memory (GB)':<24}{configuration['resources']['memory_gb']:>24}")
    print(f"{'Services':<24}{', '.join(configuration['services']):>24}")

    print(separator)


def demonstrate_deployment_configuration() -> None:
    print("\n--- DEPLOYMENT CONFIGURATION MANAGEMENT ---")

    template = {
        "environment": "template",
        "application": {
            "hostname": "localhost",
            "replicas": 1,
        },
        "resources": {
            "cpu": 1,
            "memory_gb": 2,
        },
        "services": ["api", "database"],
    }

    development = create_environment_configuration(
        template=template,
        environment="development",
        hostname="dev-api-01",
        replicas=1,
        cpu=2,
        memory_gb=4,
    )

    staging = create_environment_configuration(
        template=template,
        environment="staging",
        hostname="staging-api-01",
        replicas=2,
        cpu=4,
        memory_gb=8,
    )

    production = create_environment_configuration(
        template=template,
        environment="production",
        hostname="prod-api-01",
        replicas=4,
        cpu=8,
        memory_gb=16,
    )

    production["services"].append("monitoring")

    display_configuration(development)
    display_configuration(staging)
    display_configuration(production)

    print("\n--- CONFIGURATION ISOLATION ---")

    print(f"Template environment: {template['environment']}")
    print(f"Template services: {template['services']}")

    print(f"Development services: {development['services']}")
    print(f"Staging services: {staging['services']}")
    print(f"Production services: {production['services']}")

    print(
        "Development and production share resources:",
        development["resources"] is production["resources"],
    )

    print(
        "Template and production share services:",
        template["services"] is production["services"],
    )


def main() -> None:
    demonstrate_immutable_objects()
    demonstrate_mutable_objects()
    demonstrate_shared_references()
    demonstrate_rebinding_vs_mutation()
    demonstrate_tuple_immutability()
    demonstrate_mutable_objects_inside_tuple()
    demonstrate_list_copy_methods()
    demonstrate_shallow_copy()
    demonstrate_deep_copy()
    demonstrate_nested_list_copying()
    demonstrate_deep_copy_shared_structure()
    demonstrate_circular_references()
    demonstrate_repeated_list_references()
    demonstrate_function_argument_mutation()
    demonstrate_hashability()
    demonstrate_immutable_collection_operations()
    demonstrate_deployment_configuration()


if __name__ == "__main__":
    main()
