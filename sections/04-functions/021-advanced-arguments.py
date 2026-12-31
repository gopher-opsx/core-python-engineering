from datetime import datetime, timezone
from inspect import signature


def connect_service(
    hostname: str,
    port: int = 443,
    timeout: int = 30,
) -> str:

    return f"Connecting to {hostname}:{port} with timeout={timeout}s"


def demonstrate_default_arguments() -> None:
    print("\n--- DEFAULT ARGUMENTS ---")

    print(connect_service("api.example.com"))

    print(connect_service("api.example.com", 8443))

    print(
        connect_service(
            "api.example.com",
            timeout=60,
        )
    )

    print(
        connect_service(
            "api.example.com",
            port=8080,
            timeout=15,
        )
    )


def demonstrate_default_evaluation() -> None:
    print("\n--- DEFAULT ARGUMENT EVALUATION ---")

    def create_default() -> int:
        print("Evaluating default value")

        return 30

    def configure_timeout(
        timeout: int = create_default(),
    ) -> int:

        return timeout

    print("Function defined")

    print(f"First call: {configure_timeout()}")
    print(f"Second call: {configure_timeout()}")
    print(f"Explicit value: {configure_timeout(60)}")


def demonstrate_captured_default_value() -> None:
    print("\n--- CAPTURED DEFAULT VALUE ---")

    default_timeout = 30

    def configure(
        timeout: int = default_timeout,
    ) -> int:

        return timeout

    default_timeout = 60

    print(f"Current variable: {default_timeout}")
    print(f"Function default: {configure()}")
    print(f"Explicit argument: {configure(default_timeout)}")


def demonstrate_mutable_default_problem() -> None:
    print("\n--- MUTABLE DEFAULT ARGUMENT PROBLEM ---")

    # Intentionally incorrect implementation.

    def add_service(
        service: str,
        services: list[str] = [],
    ) -> list[str]:

        services.append(service)

        return services

    first = add_service("api")

    print(f"First call: {first}")

    second = add_service("database")

    print(f"Second call: {second}")
    print(f"First result now: {first}")
    print(f"Same object: {first is second}")

    third = add_service("cache")

    print(f"Third call: {third}")

    print(f"Stored defaults: {add_service.__defaults__}")


def demonstrate_safe_mutable_defaults() -> None:
    print("\n--- SAFE MUTABLE DEFAULT ARGUMENTS ---")

    def add_service(
        service: str,
        services: list[str] | None = None,
    ) -> list[str]:

        if services is None:
            services = []

        services.append(service)

        return services

    first = add_service("api")
    second = add_service("database")
    third = add_service("cache")

    print(f"First call: {first}")
    print(f"Second call: {second}")
    print(f"Third call: {third}")
    print(f"Same object: {first is second}")

    existing = ["monitoring"]

    result = add_service("worker", existing)

    print(f"Existing list: {existing}")
    print(f"Returned list: {result}")
    print(f"Same supplied object: {existing is result}")


def demonstrate_none_versus_truthiness() -> None:
    print("\n--- NONE VERSUS TRUTHINESS ---")

    def incorrect(
        services: list[str] | None = None,
    ) -> list[str]:

        services = services or []

        services.append("api")

        return services

    def correct(
        services: list[str] | None = None,
    ) -> list[str]:

        if services is None:
            services = []

        services.append("api")

        return services

    first_input: list[str] = []
    second_input: list[str] = []

    first_result = incorrect(first_input)
    second_result = correct(second_input)

    print(f"Incorrect original: {first_input}")
    print(f"Incorrect result: {first_result}")
    print(f"Incorrect identity: {first_input is first_result}")

    print(f"Correct original: {second_input}")
    print(f"Correct result: {second_result}")
    print(f"Correct identity: {second_input is second_result}")


def demonstrate_dynamic_defaults() -> None:
    print("\n--- DYNAMIC DEFAULT VALUES ---")

    def create_event(
        message: str,
        timestamp: datetime | None = None,
    ) -> dict[str, str]:

        if timestamp is None:
            timestamp = datetime.now(timezone.utc)

        return {
            "message": message,
            "timestamp": timestamp.isoformat(),
        }

    fixed_timestamp = datetime(
        2026,
        1,
        1,
        12,
        0,
        tzinfo=timezone.utc,
    )

    fixed_event = create_event(
        "Service started",
        fixed_timestamp,
    )

    current_event = create_event(
        "Health check completed",
    )

    print(f"Fixed event: {fixed_event}")
    print(f"Current event: {current_event}")


def calculate_ratio(
    numerator: float,
    denominator: float,
    /,
) -> float:

    return numerator / denominator


def demonstrate_positional_only_parameters() -> None:
    print("\n--- POSITIONAL-ONLY PARAMETERS ---")

    result = calculate_ratio(50, 100)

    print(f"Ratio: {result}")

    try:
        calculate_ratio(
            numerator=50,
            denominator=100,
        )  # type: ignore

    except TypeError as error:
        print(f"Invalid call: {type(error).__name__}")


def deploy_service(
    *,
    service: str,
    environment: str,
    replicas: int = 1,
) -> str:

    return f"Deploying {service} to {environment} with {replicas} replicas"


def demonstrate_keyword_only_parameters() -> None:
    print("\n--- KEYWORD-ONLY PARAMETERS ---")

    print(
        deploy_service(
            service="api",
            environment="production",
            replicas=3,
        )
    )

    print(
        deploy_service(
            service="cache",
            environment="staging",
        )
    )

    try:
        deploy_service(
            "api",
            "production",
        )  # type: ignore

    except TypeError as error:
        print(f"Invalid call: {type(error).__name__}")


def configure_service(
    hostname: str,
    /,
    port: int = 443,
    *,
    tls: bool = True,
    timeout: int = 30,
) -> dict[str, str | int | bool]:

    return {
        "hostname": hostname,
        "port": port,
        "tls": tls,
        "timeout": timeout,
    }


def demonstrate_combined_parameter_types() -> None:
    print("\n--- COMBINED PARAMETER TYPES ---")

    first = configure_service("api-01")

    second = configure_service(
        "api-02",
        8443,
        tls=True,
        timeout=60,
    )

    third = configure_service(
        "cache-01",
        port=6379,
        tls=False,
    )

    print(f"First configuration: {first}")
    print(f"Second configuration: {second}")
    print(f"Third configuration: {third}")


def calculate_total(*values: int) -> int:
    print(f"Received arguments: {values}")
    print(f"Argument type: {type(values).__name__}")

    return sum(values)


def demonstrate_variadic_positional_arguments() -> None:
    print("\n--- VARIADIC POSITIONAL ARGUMENTS ---")

    print(f"No arguments: {calculate_total()}")
    print(f"One argument: {calculate_total(10)}")
    print(f"Three arguments: {calculate_total(10, 20, 30)}")
    print(f"Five arguments: {calculate_total(1, 2, 3, 4, 5)}")


def calculate_average(
    *measurements: float,
    precision: int = 2,
) -> float | None:

    if not measurements:
        return None

    average = sum(measurements) / len(measurements)

    return round(average, precision)


def demonstrate_args_with_keyword_only() -> None:
    print("\n--- ARGS WITH KEYWORD-ONLY PARAMETERS ---")

    first = calculate_average(45, 85, 92, 25, 35)

    second = calculate_average(
        45,
        85,
        92,
        25,
        35,
        precision=0,
    )

    empty = calculate_average()

    print(f"Default precision: {first}")
    print(f"Custom precision: {second}")
    print(f"Empty input: {empty}")


def collect_metadata(
    **metadata: str | int | bool,
) -> dict[str, str | int | bool]:

    print(f"Received metadata: {metadata}")
    print(f"Argument type: {type(metadata).__name__}")

    return metadata


def demonstrate_variadic_keyword_arguments() -> None:
    print("\n--- VARIADIC KEYWORD ARGUMENTS ---")

    first = collect_metadata()

    second = collect_metadata(
        environment="production",
        region="eu-central",
        replicas=3,
        enabled=True,
    )

    print(f"Empty metadata: {first}")
    print(f"Service metadata: {second}")


def create_log_entry(
    level: str,
    *messages: str,
    timestamp: str = "UNSPECIFIED",
    **context: str | int | bool,
) -> dict[str, object]:

    return {
        "level": level.upper(),
        "message": " ".join(messages),
        "timestamp": timestamp,
        "context": context,
    }


def demonstrate_args_and_kwargs() -> None:
    print("\n--- COMBINING ARGS AND KWARGS ---")

    entry = create_log_entry(
        "warning",
        "High CPU",
        "detected",
        timestamp="2026-01-01T12:00:00Z",
        hostname="api-01",
        cpu=85,
        environment="production",
    )

    print(f"Level: {entry['level']}")
    print(f"Message: {entry['message']}")
    print(f"Timestamp: {entry['timestamp']}")
    print(f"Context: {entry['context']}")


def calculate_capacity(
    used: int,
    capacity: int,
) -> float:

    return used / capacity * 100


def demonstrate_iterable_unpacking() -> None:
    print("\n--- ITERABLE ARGUMENT UNPACKING ---")

    list_arguments = [550, 800]

    tuple_arguments = (650, 800)

    generator_arguments = (value for value in [920, 1000])

    first = calculate_capacity(*list_arguments)

    second = calculate_capacity(*tuple_arguments)

    third = calculate_capacity(*generator_arguments)

    print(f"List arguments: {first:.2f}%")
    print(f"Tuple arguments: {second:.2f}%")
    print(f"Generator arguments: {third:.2f}%")

    print(
        "Generator after consumption:",
        list(generator_arguments),
    )


def demonstrate_dictionary_unpacking() -> None:
    print("\n--- DICTIONARY ARGUMENT UNPACKING ---")

    configuration = {
        "used": 550,
        "capacity": 800,
    }

    result = calculate_capacity(**configuration)

    print(f"Configuration: {configuration}")
    print(f"Utilization: {result:.2f}%")

    deployment = {
        "service": "api",
        "environment": "production",
        "replicas": 3,
    }

    print(deploy_service(**deployment))  # type: ignore


def demonstrate_multiple_unpacking() -> None:
    print("\n--- MULTIPLE ARGUMENT UNPACKING ---")

    first = [10, 20]
    second = (30, 40)

    total = calculate_total(
        *first,
        *second,
        50,
    )

    defaults = {
        "service": "api",
        "environment": "staging",
        "replicas": 1,
    }

    overrides = {
        "environment": "production",
        "replicas": 3,
    }

    configuration = defaults | overrides

    print(f"Total: {total}")
    print(f"Merged configuration: {configuration}")

    print(deploy_service(**configuration))  # type: ignore


def demonstrate_argument_binding_errors() -> None:
    print("\n--- ARGUMENT BINDING ERRORS ---")

    try:
        calculate_capacity(550)  # type: ignore

    except TypeError as error:
        print(f"Missing argument: {type(error).__name__}")

    try:
        calculate_capacity(
            550,
            800,
            1000,
        )  # type: ignore

    except TypeError as error:
        print(f"Excess positional arguments: {type(error).__name__}")

    try:
        calculate_capacity(
            550,
            used=600,
            capacity=800,
        )  # type: ignore

    except TypeError as error:
        print(f"Duplicate parameter value: {type(error).__name__}")

    try:
        calculate_capacity(
            used=550,
            capacity=800,
            timeout=30,
        )  # type: ignore

    except TypeError as error:
        print(f"Unexpected keyword: {type(error).__name__}")

    try:
        first = {"used": 550}
        second = {"used": 600, "capacity": 800}

        calculate_capacity(
            **first,
            **second,
        )

    except TypeError as error:
        print(f"Duplicate unpacked keyword: {type(error).__name__}")

    try:
        invalid = {1: "api"}

        collect_metadata(**invalid)  # type: ignore

    except TypeError as error:
        print(f"Non-string keyword: {type(error).__name__}")


def demonstrate_positional_only_name_collision() -> None:
    print("\n--- POSITIONAL-ONLY NAME COLLISION ---")

    def create_record(
        name: str,
        /,
        **metadata: str,
    ) -> dict[str, object]:

        return {
            "record_name": name,
            "metadata": metadata,
        }

    record = create_record(
        "api-01",
        name="API Service",
        environment="production",
    )

    print(f"Record: {record}")


def demonstrate_function_signature() -> None:
    print("\n--- FUNCTION SIGNATURE INSPECTION ---")

    function_signature = signature(configure_service)

    print(f"Signature: {function_signature}")

    for name, parameter in function_signature.parameters.items():
        print(f"{name}: {parameter.kind.name}")

    bound = function_signature.bind(
        "api-01",
        timeout=60,
    )

    print(f"Bound arguments: {dict(bound.arguments)}")

    bound.apply_defaults()

    print(f"With defaults: {dict(bound.arguments)}")

    try:
        function_signature.bind(
            hostname="api-01",
        )

    except TypeError as error:
        print(f"Invalid binding: {type(error).__name__}")


def demonstrate_parameter_ordering() -> None:
    print("\n--- PARAMETER ORDERING RULES ---")

    examples = {
        "Non-default after default": ("def invalid(first=1, second):\n    pass\n"),
        "Keyword-only required after default": (
            "def valid(*, first=1, second):\n    pass\n"
        ),
        "Parameter after kwargs": ("def invalid(**kwargs, value):\n    pass\n"),
        "Duplicate parameter": ("def invalid(value, value):\n    pass\n"),
    }

    for description, source in examples.items():
        try:
            compile(
                source,
                "<signature-example>",
                "exec",
            )

        except SyntaxError:
            print(f"{description}: SyntaxError")

        else:
            print(f"{description}: Valid syntax")


def demonstrate_complete_signature() -> None:
    print("\n--- COMPLETE FUNCTION SIGNATURE ---")

    def process(
        operation: str,
        /,
        target: str,
        *values: int,
        dry_run: bool = True,
        **metadata: str,
    ) -> dict[str, object]:

        return {
            "operation": operation,
            "target": target,
            "values": values,
            "dry_run": dry_run,
            "metadata": metadata,
        }

    result = process(
        "scale",
        "api",
        2,
        3,
        5,
        dry_run=False,
        environment="production",
        region="eu-central",
    )

    for name, value in result.items():
        print(f"{name}: {value}")


def build_deployment_config(
    service: str,
    /,
    *,
    environment: str,
    image: str,
    replicas: int = 1,
    port: int = 8080,
    cpu_millicores: int = 250,
    memory_mib: int = 256,
    labels: dict[str, str] | None = None,
    **annotations: str,
) -> dict[str, object]:

    if not service.strip():
        raise ValueError("Service name cannot be empty")

    if environment not in {
        "development",
        "staging",
        "production",
    }:
        raise ValueError("Unsupported environment")

    if not image.strip():
        raise ValueError("Image cannot be empty")

    if type(replicas) is not int or replicas < 1:
        raise ValueError("Replicas must be a positive integer")

    if type(port) is not int or not 1 <= port <= 65535:
        raise ValueError("Invalid service port")

    if type(cpu_millicores) is not int or cpu_millicores <= 0:
        raise ValueError("CPU request must be positive")

    if type(memory_mib) is not int or memory_mib <= 0:
        raise ValueError("Memory request must be positive")

    default_labels = {
        "app": service,
        "environment": environment,
    }

    merged_labels = {
        **(labels if labels is not None else {}),
        **default_labels,
    }

    return {
        "service": service,
        "environment": environment,
        "image": image,
        "replicas": replicas,
        "port": port,
        "resources": {
            "cpu_millicores": cpu_millicores,
            "memory_mib": memory_mib,
        },
        "labels": merged_labels,
        "annotations": annotations,
    }


def display_deployment(
    configuration: dict[str, object],
) -> None:

    print(f"\nService: {configuration['service']}")
    print(f"Environment: {configuration['environment']}")
    print(f"Image: {configuration['image']}")
    print(f"Replicas: {configuration['replicas']}")
    print(f"Port: {configuration['port']}")
    print(f"Resources: {configuration['resources']}")
    print(f"Labels: {configuration['labels']}")
    print(f"Annotations: {configuration['annotations']}")


def demonstrate_deployment_configuration() -> None:
    print("\n--- PRACTICAL DEPLOYMENT CONFIGURATION ---")

    defaults = {
        "environment": "staging",
        "replicas": 1,
        "port": 8080,
        "cpu_millicores": 250,
        "memory_mib": 256,
    }

    production = {
        "environment": "production",
        "replicas": 3,
        "cpu_millicores": 500,
        "memory_mib": 512,
    }

    shared_labels = {
        "team": "infrastructure",
        "managed-by": "python",
    }

    production_options = defaults | production

    api = build_deployment_config(
        "api",
        image="example/api:1.0.0",
        labels=shared_labels,
        owner="backend-team",
        description="Public application API",
        **production_options,  # type: ignore
    )

    worker = build_deployment_config(
        "worker",
        image="example/worker:1.0.0",
        labels=shared_labels,
        owner="processing-team",
        **production_options,  # type: ignore
    )

    cache_options = defaults | {
        "port": 6379,
    }

    cache = build_deployment_config(
        "cache",
        image="redis:7",
        labels=shared_labels,
        owner="infrastructure-team",
        **cache_options,  # type: ignore
    )

    configurations = [api, worker, cache]

    for configuration in configurations:
        display_deployment(configuration)

    total_replicas = sum(
        int(configuration["replicas"])  # type: ignore
        for configuration in configurations
    )

    total_cpu = 0
    total_memory = 0

    for configuration in configurations:
        replicas = int(configuration["replicas"])  # type: ignore

        resources = configuration["resources"]

        if not isinstance(resources, dict):
            raise TypeError("Invalid resource configuration")

        total_cpu += replicas * resources["cpu_millicores"]

        total_memory += replicas * resources["memory_mib"]

    print("\nDEPLOYMENT SUMMARY")

    print(f"Total services: {len(configurations)}")
    print(f"Total replicas: {total_replicas}")
    print(f"Requested CPU: {total_cpu} millicores")
    print(f"Requested CPU cores: {total_cpu / 1000:.2f}")
    print(f"Requested memory: {total_memory} MiB")
    print(f"Requested memory: {total_memory / 1024:.2f} GiB")

    print(f"Original shared labels: {shared_labels}")

    print(
        "Independent label dictionaries:",
        api["labels"] is not worker["labels"],
    )

    print("\nINVALID CONFIGURATION TESTS")

    invalid_cases = [
        {
            "environment": "production",
            "image": "example/api:1.0.0",
            "replicas": 0,
        },
        {
            "environment": "production",
            "image": "example/api:1.0.0",
            "port": 70000,
        },
        {
            "environment": "unknown",
            "image": "example/api:1.0.0",
        },
        {
            "environment": "production",
            "image": "example/api:1.0.0",
            "cpu_millicores": -100,
        },
    ]

    for options in invalid_cases:
        try:
            build_deployment_config(
                "invalid-service",
                **options,  # type: ignore
            )

        except ValueError as error:
            print(f"Rejected configuration: {error}")


def main() -> None:
    demonstrate_default_arguments()
    demonstrate_default_evaluation()
    demonstrate_captured_default_value()
    demonstrate_mutable_default_problem()
    demonstrate_safe_mutable_defaults()
    demonstrate_none_versus_truthiness()
    demonstrate_dynamic_defaults()
    demonstrate_positional_only_parameters()
    demonstrate_keyword_only_parameters()
    demonstrate_combined_parameter_types()
    demonstrate_variadic_positional_arguments()
    demonstrate_args_with_keyword_only()
    demonstrate_variadic_keyword_arguments()
    demonstrate_args_and_kwargs()
    demonstrate_iterable_unpacking()
    demonstrate_dictionary_unpacking()
    demonstrate_multiple_unpacking()
    demonstrate_argument_binding_errors()
    demonstrate_positional_only_name_collision()
    demonstrate_function_signature()
    demonstrate_parameter_ordering()
    demonstrate_complete_signature()
    demonstrate_deployment_configuration()


if __name__ == "__main__":
    main()
