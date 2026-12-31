def calculate_percentage(used: float, capacity: float) -> float:
    return (used / capacity) * 100


def determine_status(utilization: float) -> str:
    if utilization >= 90:
        return "CRITICAL"

    if utilization >= 75:
        return "WARNING"

    return "HEALTHY"


def display_report(
    hostname: str,
    cpu_utilization: float,
    memory_utilization: float,
) -> None:
    cpu_status = determine_status(cpu_utilization)
    memory_status = determine_status(memory_utilization)

    print("=" * 50)
    print("SERVER RESOURCE REPORT")
    print("=" * 50)

    print(f"Hostname: {hostname}")
    print(f"CPU utilization: {cpu_utilization:.2f}%")
    print(f"CPU status: {cpu_status}")
    print(f"Memory utilization: {memory_utilization:.2f}%")
    print(f"Memory status: {memory_status}")

    print("=" * 50)


def main() -> None:
    hostname = "app-server-01"

    cpu_capacity = 8.0
    cpu_used = 5.5

    memory_capacity = 32.0
    memory_used = 26.0

    cpu_utilization = calculate_percentage(
        cpu_used,
        cpu_capacity,
    )

    memory_utilization = calculate_percentage(
        memory_used,
        memory_capacity,
    )

    display_report(
        hostname,
        cpu_utilization,
        memory_utilization,
    )


if __name__ == "__main__":
    main()
