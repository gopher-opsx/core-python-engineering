def demonstrate_boolean_type() -> None:
    print("\n--- BOOLEAN TYPE ---")

    is_running = True
    is_failed = False

    print(f"Running: {is_running}")
    print(f"Failed: {is_failed}")
    print(f"Type: {type(is_running).__name__}")

    print(f"True as integer: {int(True)}")
    print(f"False as integer: {int(False)}")
    print(f"Boolean inherits from int: {issubclass(bool, int)}")
    print(f"True equals 1: {True == 1}")
    print(f"False equals 0: {False == 0}")


def demonstrate_boolean_expressions() -> None:
    print("\n--- BOOLEAN EXPRESSIONS ---")

    cpu_utilization = 85
    threshold = 80

    is_overloaded = cpu_utilization > threshold
    is_at_threshold = cpu_utilization == threshold
    is_below_threshold = cpu_utilization < threshold

    print(f"CPU utilization: {cpu_utilization}%")
    print(f"Threshold: {threshold}%")

    print(f"Overloaded: {is_overloaded}")
    print(f"At threshold: {is_at_threshold}")
    print(f"Below threshold: {is_below_threshold}")


def demonstrate_none() -> None:
    print("\n--- NONE TYPE ---")

    server_address = None
    empty_address = ""

    print(f"Server address: {server_address}")
    print(f"Type: {type(server_address).__name__}")

    print(f"Is None: {server_address is None}")
    print(f"Is not None: {server_address is not None}")

    print(f"None equals empty string: {server_address == empty_address}")
    print(f"None equals zero: {server_address == 0}")
    print(f"None equals False: {server_address == False}")


def demonstrate_truthy_values() -> None:
    print("\n--- TRUTHY VALUES ---")

    print(f"bool(1): {bool(1)}")
    print(f"bool(-1): {bool(-1)}")
    print(f"bool(3.14): {bool(3.14)}")
    print(f"bool('Python'): {bool('Python')}")
    print(f"bool('False'): {bool('False')}")
    print(f"bool('0'): {bool('0')}")
    print(f"bool(' '): {bool(' ')}")
    print(f"bool([0]): {bool([0])}")
    print(f"bool((False,)): {bool((False,))}")
    print(f"bool({{'enabled': False}}): {bool({'enabled': False})}")
    print(f"bool({{0}}): {bool({0})}")


def demonstrate_falsy_values() -> None:
    print("\n--- FALSY VALUES ---")

    print(f"bool(False): {bool(False)}")
    print(f"bool(None): {bool(None)}")
    print(f"bool(0): {bool(0)}")
    print(f"bool(0.0): {bool(0.0)}")
    print(f"bool(0j): {bool(0j)}")
    print(f"bool(''): {bool('')}")
    print(f"bool([]): {bool([])}")
    print(f"bool(()): {bool(())}")
    print(f"bool({{}}): {bool({})}")
    print(f"bool(set()): {bool(set())}")
    print(f"bool(range(0)): {bool(range(0))}")
    print(f"bool(b''): {bool(b'')}")


def demonstrate_truthiness_in_conditions() -> None:
    print("\n--- TRUTHINESS IN CONDITIONS ---")

    hostname = "app-server-01"
    error_message = ""
    active_connections = 0

    if hostname:
        print(f"Hostname configured: {hostname}")
    else:
        print("Hostname is missing")

    if error_message:
        print(f"Error: {error_message}")
    else:
        print("No error message")

    if active_connections:
        print(f"Active connections: {active_connections}")
    else:
        print("No active connections")


def demonstrate_logical_operators() -> None:
    print("\n--- LOGICAL OPERATORS ---")

    is_running = True
    is_healthy = True
    is_maintenance = False

    is_available = is_running and is_healthy
    requires_attention = not is_healthy or is_maintenance
    accepts_traffic = is_available and not is_maintenance

    print(f"Running: {is_running}")
    print(f"Healthy: {is_healthy}")
    print(f"Maintenance: {is_maintenance}")

    print(f"Available: {is_available}")
    print(f"Requires attention: {requires_attention}")
    print(f"Accepts traffic: {accepts_traffic}")


def demonstrate_operand_return_values() -> None:
    print("\n--- LOGICAL OPERAND RETURN VALUES ---")

    first = "production"
    second = "development"
    empty = ""

    and_result = first and second
    or_result = first or second

    empty_and = empty and second
    empty_or = empty or second

    print(f"Truthy and truthy: {and_result!r}")
    print(f"Truthy or truthy: {or_result!r}")
    print(f"Falsy and truthy: {empty_and!r}")
    print(f"Falsy or truthy: {empty_or!r}")

    print(f"AND result type: {type(and_result).__name__}")
    print(f"OR result type: {type(or_result).__name__}")

    print(f"not first: {not first}")
    print(f"not empty: {not empty}")


def check_service(name: str, available: bool) -> bool:
    print(f"Checking service: {name}")
    return available


def demonstrate_short_circuit_and() -> None:
    print("\n--- SHORT-CIRCUIT AND ---")

    print("Scenario 1:")

    result = check_service("database", False) and check_service("application", True)

    print(f"Result: {result}")

    print("\nScenario 2:")

    result = check_service("database", True) and check_service("application", True)

    print(f"Result: {result}")


def demonstrate_short_circuit_or() -> None:
    print("\n--- SHORT-CIRCUIT OR ---")

    print("Scenario 1:")

    result = check_service("primary", True) or check_service("secondary", True)

    print(f"Result: {result}")

    print("\nScenario 2:")

    result = check_service("primary", False) or check_service("secondary", True)

    print(f"Result: {result}")


def demonstrate_safe_short_circuiting() -> None:
    print("\n--- SAFE SHORT-CIRCUITING ---")

    numerator = 100
    denominator = 0

    can_calculate = denominator != 0 and numerator / denominator > 10

    print(f"Numerator: {numerator}")
    print(f"Denominator: {denominator}")
    print(f"Condition satisfied: {can_calculate}")

    denominator = 5

    can_calculate = denominator != 0 and numerator / denominator > 10

    print(f"Updated denominator: {denominator}")
    print(f"Condition satisfied: {can_calculate}")


def demonstrate_default_values() -> None:
    print("\n--- DEFAULT VALUES ---")

    configured_hostname = ""
    default_hostname = "localhost"

    hostname = configured_hostname or default_hostname

    print(f"Configured hostname: {configured_hostname!r}")
    print(f"Effective hostname: {hostname}")

    configured_port = 8080
    default_port = 8000

    port = configured_port or default_port

    print(f"Configured port: {configured_port}")
    print(f"Effective port: {port}")


def demonstrate_none_vs_falsy() -> None:
    print("\n--- NONE VS FALSY VALUES ---")

    configured_retries = 0
    default_retries = 3

    truthiness_based = configured_retries or default_retries

    none_based = default_retries if configured_retries is None else configured_retries

    print(f"Configured retries: {configured_retries}")
    print(f"Truthiness-based default: {truthiness_based}")
    print(f"None-based default: {none_based}")

    missing_retries = None

    effective_retries = default_retries if missing_retries is None else missing_retries

    print(f"Missing retries: {missing_retries}")
    print(f"Effective retries: {effective_retries}")


def demonstrate_boolean_string_conversion() -> None:
    print("\n--- BOOLEAN STRING CONVERSION ---")

    raw_true = "true"
    raw_false = "false"

    print(f"bool('true'): {bool(raw_true)}")
    print(f"bool('false'): {bool(raw_false)}")

    parsed_true = raw_true.strip().casefold() == "true"
    parsed_false = raw_false.strip().casefold() == "true"

    print(f"Parsed true: {parsed_true}")
    print(f"Parsed false: {parsed_false}")


def parse_boolean(value: str) -> bool:
    normalized = value.strip().casefold()

    if normalized in ("true", "yes", "1", "on"):
        return True

    if normalized in ("false", "no", "0", "off"):
        return False

    raise ValueError(f"Invalid Boolean value: {value!r}")


def demonstrate_explicit_boolean_parsing() -> None:
    print("\n--- EXPLICIT BOOLEAN PARSING ---")

    print(f"TRUE: {parse_boolean('TRUE')}")
    print(f"false: {parse_boolean('false')}")
    print(f"yes: {parse_boolean('yes')}")
    print(f"no: {parse_boolean('no')}")
    print(f"1: {parse_boolean('1')}")
    print(f"0: {parse_boolean('0')}")
    print(f"ON: {parse_boolean(' ON ')}")
    print(f"off: {parse_boolean('off')}")

    try:
        parse_boolean("unknown")
    except ValueError as error:
        print(f"Validation error: {error}")


def demonstrate_any_and_all() -> None:
    print("\n--- ANY AND ALL ---")

    service_statuses = [True, True, False]

    any_available = any(service_statuses)
    all_available = all(service_statuses)

    print(f"Service statuses: {service_statuses}")
    print(f"Any service available: {any_available}")
    print(f"All services available: {all_available}")

    print(f"any([]): {any([])}")
    print(f"all([]): {all([])}")


def demonstrate_custom_truthiness() -> None:
    print("\n--- CUSTOM OBJECT TRUTHINESS ---")

    class ServiceHealth:
        def __init__(self, healthy: bool) -> None:
            self.healthy = healthy

        def __bool__(self) -> bool:
            return self.healthy

    healthy_service = ServiceHealth(True)
    unhealthy_service = ServiceHealth(False)

    print(f"Healthy object: {bool(healthy_service)}")
    print(f"Unhealthy object: {bool(unhealthy_service)}")

    if healthy_service:
        print("Healthy service accepts traffic")

    if not unhealthy_service:
        print("Unhealthy service rejects traffic")


def demonstrate_service_readiness() -> None:
    print("\n--- SERVICE READINESS REPORT ---")

    hostname = "production-api-01"

    is_running = True
    database_connected = True
    configuration_loaded = True
    maintenance_mode = False

    is_ready = (
        is_running
        and database_connected
        and configuration_loaded
        and not maintenance_mode
    )

    status = "READY" if is_ready else "NOT READY"

    separator = "-" * 44

    print(separator)
    print(f"{'SERVICE READINESS REPORT':^44}")
    print(separator)

    print(f"{'Hostname':<22}{hostname:>22}")
    print(f"{'Running':<22}{str(is_running):>22}")
    print(f"{'Database connected':<22}{str(database_connected):>22}")
    print(f"{'Configuration loaded':<22}{str(configuration_loaded):>22}")
    print(f"{'Maintenance mode':<22}{str(maintenance_mode):>22}")
    print(f"{'Status':<22}{status:>22}")

    print(separator)


def main() -> None:
    demonstrate_boolean_type()
    demonstrate_boolean_expressions()
    demonstrate_none()
    demonstrate_truthy_values()
    demonstrate_falsy_values()
    demonstrate_truthiness_in_conditions()
    demonstrate_logical_operators()
    demonstrate_operand_return_values()
    demonstrate_short_circuit_and()
    demonstrate_short_circuit_or()
    demonstrate_safe_short_circuiting()
    demonstrate_default_values()
    demonstrate_none_vs_falsy()
    demonstrate_boolean_string_conversion()
    demonstrate_explicit_boolean_parsing()
    demonstrate_any_and_all()
    demonstrate_custom_truthiness()
    demonstrate_service_readiness()


if __name__ == "__main__":
    main()
