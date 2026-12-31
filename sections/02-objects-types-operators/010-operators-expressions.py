def demonstrate_arithmetic_operators() -> None:
    print("\n--- ARITHMETIC OPERATORS ---")

    a = 17
    b = 5

    addition = a + b
    subtraction = a - b
    multiplication = a * b
    division = a / b
    floor_division = a // b
    remainder = a % b
    exponentiation = a**b

    print(f"Addition: {addition}")
    print(f"Subtraction: {subtraction}")
    print(f"Multiplication: {multiplication}")
    print(f"Division: {division}")
    print(f"Floor division: {floor_division}")
    print(f"Remainder: {remainder}")
    print(f"Exponentiation: {exponentiation}")


def demonstrate_comparison_operators() -> None:
    print("\n--- COMPARISON OPERATORS ---")

    cpu_usage = 85
    threshold = 80

    print(f"Equal: {cpu_usage == threshold}")
    print(f"Not equal: {cpu_usage != threshold}")
    print(f"Greater than: {cpu_usage > threshold}")
    print(f"Less than: {cpu_usage < threshold}")
    print(f"Greater than or equal: {cpu_usage >= threshold}")
    print(f"Less than or equal: {cpu_usage <= threshold}")


def demonstrate_chained_comparisons() -> None:
    print("\n--- CHAINED COMPARISONS ---")

    port = 8080
    temperature = 36.5

    valid_port = 1 <= port <= 65535
    normal_temperature = 36.0 <= temperature <= 37.5

    ascending = 10 < 20 < 30
    invalid_sequence = 10 < 30 < 20

    print(f"Valid port: {valid_port}")
    print(f"Normal temperature: {normal_temperature}")
    print(f"Ascending sequence: {ascending}")
    print(f"Invalid sequence: {invalid_sequence}")

    equivalent = port >= 1 and port <= 65535

    print(f"Equivalent expression: {equivalent}")


def demonstrate_assignment_operators() -> None:
    print("\n--- ASSIGNMENT OPERATORS ---")

    value = 10
    print(f"Initial value: {value}")

    value += 5
    print(f"After += 5: {value}")

    value -= 3
    print(f"After -= 3: {value}")

    value *= 2
    print(f"After *= 2: {value}")

    value //= 5
    print(f"After //= 5: {value}")

    value %= 3
    print(f"After %= 3: {value}")

    value **= 3
    print(f"After **= 3: {value}")

    ratio = 100
    ratio /= 4

    print(f"After /= 4: {ratio}")
    print(f"Result type: {type(ratio).__name__}")


def demonstrate_unary_operators() -> None:
    print("\n--- UNARY OPERATORS ---")

    value = 10
    enabled = True

    positive = +value
    negative = -value
    inverted_boolean = not enabled
    bitwise_inverted = ~value

    print(f"Unary positive: {positive}")
    print(f"Unary negative: {negative}")
    print(f"Logical NOT: {inverted_boolean}")
    print(f"Bitwise inversion: {bitwise_inverted}")


def demonstrate_logical_operators() -> None:
    print("\n--- LOGICAL OPERATORS ---")

    authenticated = True
    authorized = True
    account_locked = False

    access_granted = authenticated and authorized and not account_locked

    requires_review = not authenticated or not authorized or account_locked

    print(f"Access granted: {access_granted}")
    print(f"Requires review: {requires_review}")


def demonstrate_membership_operators() -> None:
    print("\n--- MEMBERSHIP OPERATORS ---")

    supported_environments = [
        "development",
        "staging",
        "production",
    ]

    environment = "production"
    unsupported = "testing"

    configuration = {
        "hostname": "app-server-01",
        "port": 8080,
    }

    message = "Database connection failed"

    print(f"Environment supported: {environment in supported_environments}")
    print(f"Testing unsupported: {unsupported not in supported_environments}")

    print(f"Hostname key exists: {'hostname' in configuration}")
    print(f"Port key exists: {'port' in configuration}")
    print(f"8080 in dictionary keys: {8080 in configuration}")
    print(f"8080 in dictionary values: {8080 in configuration.values()}")

    print(f"Contains 'Database': {'Database' in message}")
    print(f"Contains 'database': {'database' in message}")
    print(f"Case-insensitive match: {'database' in message.casefold()}")


def demonstrate_identity_operators() -> None:
    print("\n--- IDENTITY OPERATORS ---")

    first = ["server-01", "server-02"]
    second = ["server-01", "server-02"]
    third = first

    print(f"First equals second: {first == second}")
    print(f"First is second: {first is second}")
    print(f"First is third: {first is third}")
    print(f"First is not second: {first is not second}")

    missing_value = None

    print(f"Value is None: {missing_value is None}")


def demonstrate_bitwise_operators() -> None:
    print("\n--- BITWISE OPERATORS ---")

    a = 0b1100
    b = 0b1010

    and_result = a & b
    or_result = a | b
    xor_result = a ^ b
    not_result = ~a
    left_shift = a << 1
    right_shift = a >> 1

    print(f"A:           {a:04b} ({a})")
    print(f"B:           {b:04b} ({b})")

    print(f"AND:         {and_result:04b} ({and_result})")
    print(f"OR:          {or_result:04b} ({or_result})")
    print(f"XOR:         {xor_result:04b} ({xor_result})")
    print(f"NOT:         {not_result}")

    print(f"Left shift:  {left_shift:05b} ({left_shift})")
    print(f"Right shift: {right_shift:04b} ({right_shift})")

    mask = 0b1111
    inverted_four_bits = ~a & mask

    print(f"4-bit NOT:   {inverted_four_bits:04b} ({inverted_four_bits})")


def demonstrate_permission_bitmask() -> None:
    print("\n--- PERMISSION BITMASK ---")

    READ = 0b001
    WRITE = 0b010
    EXECUTE = 0b100

    permissions = READ | WRITE

    print(f"Initial permissions: {permissions:03b}")

    can_read = bool(permissions & READ)
    can_write = bool(permissions & WRITE)
    can_execute = bool(permissions & EXECUTE)

    print(f"Read allowed: {can_read}")
    print(f"Write allowed: {can_write}")
    print(f"Execute allowed: {can_execute}")

    permissions |= EXECUTE

    print(f"After granting execute: {permissions:03b}")

    permissions &= ~WRITE

    print(f"After removing write: {permissions:03b}")

    permissions ^= READ

    print(f"After toggling read: {permissions:03b}")

    required_permissions = READ | EXECUTE

    has_all_required = (permissions & required_permissions) == required_permissions

    print(f"Has all required permissions: {has_all_required}")


def demonstrate_operator_precedence() -> None:
    print("\n--- OPERATOR PRECEDENCE ---")

    result_1 = 10 + 5 * 2
    result_2 = (10 + 5) * 2

    result_3 = 2**3**2
    result_4 = (2**3) ** 2

    result_5 = -(2**2)
    result_6 = (-2) ** 2

    result_7 = 10 - 3 - 2
    result_8 = 10 - (3 - 2)

    result_9 = True or False and False
    result_10 = (True or False) and False

    print(f"10 + 5 * 2: {result_1}")
    print(f"(10 + 5) * 2: {result_2}")

    print(f"2 ** 3 ** 2: {result_3}")
    print(f"(2 ** 3) ** 2: {result_4}")

    print(f"-2 ** 2: {result_5}")
    print(f"(-2) ** 2: {result_6}")

    print(f"10 - 3 - 2: {result_7}")
    print(f"10 - (3 - 2): {result_8}")

    print(f"True or False and False: {result_9}")
    print(f"(True or False) and False: {result_10}")


def demonstrate_assignment_expression() -> None:
    print("\n--- ASSIGNMENT EXPRESSION ---")

    hostname = "production-api-01"

    if (hostname_length := len(hostname)) > 10:
        print(f"Long hostname: {hostname}")
        print(f"Hostname length: {hostname_length}")

    configuration = "   production   "

    if normalized := configuration.strip():
        print(f"Normalized configuration: {normalized}")

    print(f"Stored hostname length: {hostname_length}")
    print(f"Stored normalized value: {normalized}")


def demonstrate_conditional_expression() -> None:
    print("\n--- CONDITIONAL EXPRESSION ---")

    cpu_usage = 85
    threshold = 80

    status = "WARNING" if cpu_usage >= threshold else "HEALTHY"

    maintenance_mode = False

    service_state = "MAINTENANCE" if maintenance_mode else "AVAILABLE"

    print(f"CPU status: {status}")
    print(f"Service state: {service_state}")


def demonstrate_augmented_assignment_behavior() -> None:
    print("\n--- AUGMENTED ASSIGNMENT BEHAVIOR ---")

    first = 10
    second = first

    first += 5

    print(f"First integer: {first}")
    print(f"Second integer: {second}")

    servers = ["server-01"]
    shared_servers = servers

    servers += ["server-02"]

    print(f"Servers after +=: {servers}")
    print(f"Shared servers: {shared_servers}")
    print(f"Same list object: {servers is shared_servers}")

    servers = servers + ["server-03"]

    print(f"Servers after +: {servers}")
    print(f"Shared servers: {shared_servers}")
    print(f"Same list object: {servers is shared_servers}")


def demonstrate_resource_capacity_report() -> None:
    print("\n--- RESOURCE CAPACITY REPORT ---")

    hostname = "production-api-01"

    total_cpu = 16
    used_cpu = 12

    total_memory = 64
    used_memory = 52

    warning_threshold = 75
    critical_threshold = 90

    cpu_usage = used_cpu / total_cpu * 100
    memory_usage = used_memory / total_memory * 100

    available_cpu = total_cpu - used_cpu
    available_memory = total_memory - used_memory

    is_critical = cpu_usage >= critical_threshold or memory_usage >= critical_threshold

    is_warning = (
        warning_threshold <= cpu_usage < critical_threshold
        or warning_threshold <= memory_usage < critical_threshold
    )

    if is_critical:
        status = "CRITICAL"
    elif is_warning:
        status = "WARNING"
    else:
        status = "HEALTHY"

    separator = "-" * 48

    print(separator)
    print(f"{'RESOURCE CAPACITY REPORT':^48}")
    print(separator)

    print(f"{'Hostname':<24}{hostname:>24}")
    print(f"{'CPU utilization':<24}{cpu_usage:>23.2f}%")
    print(f"{'Memory utilization':<24}{memory_usage:>23.2f}%")
    print(f"{'Available CPU':<24}{available_cpu:>24}")
    print(f"{'Available memory (GB)':<24}{available_memory:>24}")
    print(f"{'Critical condition':<24}{str(is_critical):>24}")
    print(f"{'Warning condition':<24}{str(is_warning):>24}")
    print(f"{'Overall status':<24}{status:>24}")

    print(separator)


def main() -> None:
    demonstrate_arithmetic_operators()
    demonstrate_comparison_operators()
    demonstrate_chained_comparisons()
    demonstrate_assignment_operators()
    demonstrate_unary_operators()
    demonstrate_logical_operators()
    demonstrate_membership_operators()
    demonstrate_identity_operators()
    demonstrate_bitwise_operators()
    demonstrate_permission_bitmask()
    demonstrate_operator_precedence()
    demonstrate_assignment_expression()
    demonstrate_conditional_expression()
    demonstrate_augmented_assignment_behavior()
    demonstrate_resource_capacity_report()


if __name__ == "__main__":
    main()
