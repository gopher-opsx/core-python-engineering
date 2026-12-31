def demonstrate_variable_assignment() -> None:
    print("\n--- VARIABLE ASSIGNMENT ---")

    hostname = "app-server-01"
    cpu_count = 8
    memory_gb = 32.0
    is_running = True

    print(f"Hostname: {hostname}")
    print(f"CPU count: {cpu_count}")
    print(f"Memory: {memory_gb} GB")
    print(f"Running: {is_running}")


def demonstrate_object_properties() -> None:
    print("\n--- OBJECT PROPERTIES ---")

    value = 100

    print(f"Value: {value}")
    print(f"Type: {type(value).__name__}")
    print(f"Identity: {id(value)}")


def demonstrate_shared_references() -> None:
    print("\n--- SHARED OBJECT REFERENCES ---")

    primary = 1000
    secondary = primary

    print(f"Primary: {primary}")
    print(f"Secondary: {secondary}")

    print(f"Primary identity: {id(primary)}")
    print(f"Secondary identity: {id(secondary)}")

    print(f"Same object: {primary is secondary}")


def demonstrate_reassignment() -> None:
    print("\n--- VARIABLE REASSIGNMENT ---")

    primary = 1000
    secondary = primary

    print("Before reassignment:")
    print(f"Primary: {primary}")
    print(f"Secondary: {secondary}")
    print(f"Same object: {primary is secondary}")

    primary = 2000

    print("\nAfter reassignment:")
    print(f"Primary: {primary}")
    print(f"Secondary: {secondary}")
    print(f"Same object: {primary is secondary}")


def demonstrate_dynamic_typing() -> None:
    print("\n--- DYNAMIC TYPING ---")

    value = 100
    print(f"Value: {value}, Type: {type(value).__name__}")

    value = "Python"
    print(f"Value: {value}, Type: {type(value).__name__}")

    value = 3.14
    print(f"Value: {value}, Type: {type(value).__name__}")

    value = True
    print(f"Value: {value}, Type: {type(value).__name__}")


def demonstrate_multiple_assignment() -> None:
    print("\n--- MULTIPLE ASSIGNMENT ---")

    hostname, cpu_count, memory_gb = "db-server-01", 16, 64

    print(f"Hostname: {hostname}")
    print(f"CPU count: {cpu_count}")
    print(f"Memory: {memory_gb} GB")

    x, y = 10, 20

    print(f"Before swapping: x={x}, y={y}")

    x, y = y, x

    print(f"After swapping: x={x}, y={y}")


def demonstrate_type_annotations() -> None:
    print("\n--- TYPE ANNOTATIONS ---")

    hostname: str = "web-server-01"
    port: int = 8080
    timeout: float = 30.0
    enabled: bool = True

    print(f"Hostname: {hostname}")
    print(f"Port: {port}")
    print(f"Timeout: {timeout}")
    print(f"Enabled: {enabled}")


def demonstrate_equality_and_identity() -> None:
    print("\n--- EQUALITY AND IDENTITY ---")

    first = ["server-01", "server-02"]
    second = ["server-01", "server-02"]
    third = first

    print(f"First equals second: {first == second}")
    print(f"First is second: {first is second}")

    print(f"First equals third: {first == third}")
    print(f"First is third: {first is third}")


def main() -> None:
    demonstrate_variable_assignment()

    demonstrate_object_properties()

    demonstrate_shared_references()

    demonstrate_reassignment()

    demonstrate_dynamic_typing()

    demonstrate_multiple_assignment()

    demonstrate_type_annotations()

    demonstrate_equality_and_identity()


if __name__ == "__main__":
    main()
