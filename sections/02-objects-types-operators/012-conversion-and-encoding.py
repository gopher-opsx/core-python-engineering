import base64
import json
import struct


def demonstrate_implicit_conversion() -> None:
    print("\n--- IMPLICIT TYPE CONVERSION ---")

    integer_value = 10
    float_value = 2.5

    result = integer_value + float_value

    print(f"Integer: {integer_value}")
    print(f"Float: {float_value}")
    print(f"Result: {result}")
    print(f"Result type: {type(result).__name__}")

    complex_result = integer_value + 3j

    print(f"Complex result: {complex_result}")
    print(f"Result type: {type(complex_result).__name__}")


def demonstrate_explicit_conversion() -> None:
    print("\n--- EXPLICIT TYPE CONVERSION ---")

    raw_port = "8080"
    raw_temperature = "36.5"
    raw_enabled = 1

    port = int(raw_port)
    temperature = float(raw_temperature)
    enabled = bool(raw_enabled)

    port_as_string = str(port)
    temperature_as_integer = int(temperature)

    print(f"Port: {port}, type: {type(port).__name__}")
    print(f"Temperature: {temperature}, type: {type(temperature).__name__}")
    print(f"Enabled: {enabled}, type: {type(enabled).__name__}")

    print(f"Port as string: {port_as_string!r}")
    print(f"Temperature as integer: {temperature_as_integer}")

    print(f"int(3.9): {int(3.9)}")
    print(f"int(-3.9): {int(-3.9)}")


def demonstrate_numeric_base_conversion() -> None:
    print("\n--- NUMERIC BASE CONVERSION ---")

    binary_value = "11001000"
    octal_value = "310"
    hexadecimal_value = "C8"

    binary_to_integer = int(binary_value, 2)
    octal_to_integer = int(octal_value, 8)
    hexadecimal_to_integer = int(hexadecimal_value, 16)

    automatic_base = int("0xC8", 0)

    print(f"Binary to integer: {binary_to_integer}")
    print(f"Octal to integer: {octal_to_integer}")
    print(f"Hexadecimal to integer: {hexadecimal_to_integer}")
    print(f"Automatic base detection: {automatic_base}")

    value = 200

    print(f"Integer to binary: {bin(value)}")
    print(f"Integer to octal: {oct(value)}")
    print(f"Integer to hexadecimal: {hex(value)}")


def demonstrate_conversion_failures() -> None:
    print("\n--- CONVERSION FAILURES ---")

    invalid_values = [
        "8080",
        " 443 ",
        "36.5",
        "invalid",
        "",
        None,
    ]

    for value in invalid_values:
        try:
            converted = int(value)
        except (ValueError, TypeError) as error:
            print(f"{value!r}: {type(error).__name__}")
        else:
            print(f"{value!r}: converted to {converted}")


def demonstrate_collection_conversion() -> None:
    print("\n--- COLLECTION CONVERSION ---")

    services = ["api", "database", "api", "cache"]

    services_tuple = tuple(services)
    unique_services = set(services)
    sorted_services = sorted(unique_services)

    service_pairs = [
        ("api", 8080),
        ("database", 5432),
        ("cache", 6379),
    ]

    service_ports = dict(service_pairs)

    characters = list("Python")

    print(f"Original list: {services}")
    print(f"Tuple: {services_tuple}")
    print(f"Unique services: {sorted_services}")
    print(f"Dictionary: {service_ports}")
    print(f"Dictionary keys: {list(service_ports)}")
    print(f"Dictionary values: {list(service_ports.values())}")
    print(f"String to list: {characters}")


def demonstrate_unicode_code_points() -> None:
    print("\n--- UNICODE CODE POINTS ---")

    characters = ["A", "é", "€", "中", "🐍"]

    for character in characters:
        code_point = ord(character)

        print(
            f"Character: {character} | "
            f"Decimal: {code_point} | "
            f"Unicode: U+{code_point:04X}"
        )

    print(f"chr(65): {chr(65)}")
    print(f"chr(8364): {chr(8364)}")
    print(f"chr(128013): {chr(128013)}")


def demonstrate_bytes_objects() -> None:
    print("\n--- BYTES OBJECTS ---")

    binary_data = b"ABC"

    print(f"Bytes object: {binary_data}")
    print(f"Object type: {type(binary_data).__name__}")
    print(f"Length: {len(binary_data)}")

    print(f"First byte: {binary_data[0]}")
    print(f"First byte type: {type(binary_data[0]).__name__}")
    print(f"First two bytes: {binary_data[:2]}")

    numeric_values = list(binary_data)

    reconstructed = bytes(numeric_values)
    zero_filled = bytes(4)

    print(f"Numeric byte values: {numeric_values}")
    print(f"Reconstructed bytes: {reconstructed}")
    print(f"Zero-filled bytes: {zero_filled}")


def demonstrate_bytearray_objects() -> None:
    print("\n--- BYTEARRAY OBJECTS ---")

    original = b"ABC"
    mutable_data = bytearray(original)

    mutable_data[0] = 90
    mutable_data.append(68)
    mutable_data.extend(b"EF")

    immutable_result = bytes(mutable_data)

    print(f"Original bytes: {original}")
    print(f"Modified bytearray: {mutable_data}")
    print(f"Numeric byte values: {list(mutable_data)}")
    print(f"Converted back to bytes: {immutable_result}")


def demonstrate_text_encoding() -> None:
    print("\n--- TEXT ENCODING ---")

    text = "Café"

    utf8_data = text.encode("utf-8")
    utf16_data = text.encode("utf-16-le")
    latin1_data = text.encode("latin-1")

    print(f"Original text: {text}")
    print(f"Character count: {len(text)}")

    print(f"UTF-8 bytes: {utf8_data}")
    print(f"UTF-8 length: {len(utf8_data)}")
    print(f"UTF-8 hexadecimal: {utf8_data.hex(' ')}")

    print(f"UTF-16 LE bytes: {utf16_data}")
    print(f"UTF-16 LE length: {len(utf16_data)}")
    print(f"UTF-16 LE hexadecimal: {utf16_data.hex(' ')}")

    print(f"Latin-1 bytes: {latin1_data}")
    print(f"Latin-1 length: {len(latin1_data)}")


def demonstrate_text_decoding() -> None:
    print("\n--- TEXT DECODING ---")

    original = "Python Café 🐍"

    encoded = original.encode("utf-8")
    decoded = encoded.decode("utf-8")

    print(f"Original text: {original}")
    print(f"Encoded bytes: {encoded}")
    print(f"Decoded text: {decoded}")

    print(f"Text length: {len(original)}")
    print(f"Byte length: {len(encoded)}")
    print(f"Round-trip successful: {original == decoded}")

    incorrect_decoding = "Café".encode("utf-8").decode("latin-1")

    print(f"Incorrect decoding: {incorrect_decoding}")


def demonstrate_encoding_errors() -> None:
    print("\n--- ENCODING AND DECODING ERRORS ---")

    text = "Café 🐍"

    try:
        text.encode("ascii")
    except UnicodeEncodeError as error:
        print(f"Encoding error: {type(error).__name__}")

    replaced_encoding = text.encode("ascii", errors="replace")
    ignored_encoding = text.encode("ascii", errors="ignore")

    print(f"ASCII with replacement: {replaced_encoding}")
    print(f"ASCII with ignored characters: {ignored_encoding}")

    invalid_utf8 = b"Python\xffEngineering"

    try:
        invalid_utf8.decode("utf-8")
    except UnicodeDecodeError as error:
        print(f"Decoding error: {type(error).__name__}")

    replaced_decoding = invalid_utf8.decode(
        "utf-8",
        errors="replace",
    )

    ignored_decoding = invalid_utf8.decode(
        "utf-8",
        errors="ignore",
    )

    print(f"Decoded with replacement: {replaced_decoding}")
    print(f"Decoded with ignored bytes: {ignored_decoding}")


def demonstrate_hexadecimal_conversion() -> None:
    print("\n--- HEXADECIMAL CONVERSION ---")

    original = b"Python"

    hexadecimal = original.hex()
    spaced_hexadecimal = original.hex(" ")

    reconstructed = bytes.fromhex(hexadecimal)

    print(f"Original bytes: {original}")
    print(f"Hexadecimal: {hexadecimal}")
    print(f"Spaced hexadecimal: {spaced_hexadecimal}")
    print(f"Reconstructed bytes: {reconstructed}")
    print(f"Round-trip successful: {original == reconstructed}")

    packet = bytes.fromhex("DE AD BE EF")

    print(f"Binary packet: {packet}")
    print(f"Packet byte values: {list(packet)}")


def demonstrate_integer_byte_conversion() -> None:
    print("\n--- INTEGER AND BYTE CONVERSION ---")

    value = 8080

    big_endian = value.to_bytes(
        length=2,
        byteorder="big",
    )

    little_endian = value.to_bytes(
        length=2,
        byteorder="little",
    )

    restored_big = int.from_bytes(
        big_endian,
        byteorder="big",
    )

    restored_little = int.from_bytes(
        little_endian,
        byteorder="little",
    )

    print(f"Original integer: {value}")
    print(f"Big-endian bytes: {big_endian.hex(' ')}")
    print(f"Little-endian bytes: {little_endian.hex(' ')}")

    print(f"Restored big-endian integer: {restored_big}")
    print(f"Restored little-endian integer: {restored_little}")

    incorrect_byte_order = int.from_bytes(
        big_endian,
        byteorder="little",
    )

    print(f"Incorrect byte order: {incorrect_byte_order}")

    signed_value = -42

    signed_bytes = signed_value.to_bytes(
        length=2,
        byteorder="big",
        signed=True,
    )

    restored_signed = int.from_bytes(
        signed_bytes,
        byteorder="big",
        signed=True,
    )

    print(f"Signed integer bytes: {signed_bytes.hex(' ')}")
    print(f"Restored signed integer: {restored_signed}")


def demonstrate_binary_structures() -> None:
    print("\n--- BINARY STRUCTURES ---")

    version = 1
    message_type = 2
    payload_length = 1024

    header_format = "!BBH"

    header = struct.pack(
        header_format,
        version,
        message_type,
        payload_length,
    )

    restored_version, restored_type, restored_length = struct.unpack(
        header_format, header
    )

    print(f"Header format: {header_format}")
    print(f"Header size: {struct.calcsize(header_format)} bytes")
    print(f"Binary header: {header.hex(' ')}")

    print(f"Restored version: {restored_version}")
    print(f"Restored message type: {restored_type}")
    print(f"Restored payload length: {restored_length}")


def demonstrate_base64_encoding() -> None:
    print("\n--- BASE64 ENCODING ---")

    original = b"Python Engineering"

    encoded = base64.b64encode(original)
    encoded_text = encoded.decode("ascii")

    decoded = base64.b64decode(
        encoded_text,
        validate=True,
    )

    print(f"Original bytes: {original}")
    print(f"Base64 bytes: {encoded}")
    print(f"Base64 text: {encoded_text}")
    print(f"Decoded bytes: {decoded}")

    print(f"Original length: {len(original)}")
    print(f"Base64 length: {len(encoded)}")
    print(f"Round-trip successful: {original == decoded}")


def demonstrate_json_serialization() -> None:
    print("\n--- JSON SERIALIZATION ---")

    configuration = {
        "hostname": "api-01",
        "port": 8080,
        "enabled": True,
        "description": "Café service",
    }

    json_text = json.dumps(
        configuration,
        ensure_ascii=False,
        separators=(",", ":"),
    )

    json_bytes = json_text.encode("utf-8")

    restored_text = json_bytes.decode("utf-8")
    restored_configuration = json.loads(restored_text)

    print(f"Original dictionary: {configuration}")
    print(f"JSON text: {json_text}")
    print(f"JSON bytes: {json_bytes}")
    print(f"Restored dictionary: {restored_configuration}")

    print(f"JSON text type: {type(json_text).__name__}")
    print(f"JSON bytes type: {type(json_bytes).__name__}")

    print(
        "Round-trip successful:",
        configuration == restored_configuration,
    )


def create_message_packet(
    message: dict[str, object],
) -> bytes:
    json_text = json.dumps(
        message,
        ensure_ascii=False,
        separators=(",", ":"),
    )

    payload = json_text.encode("utf-8")

    version = 1
    message_type = 1

    header = struct.pack(
        "!BBI",
        version,
        message_type,
        len(payload),
    )

    return header + payload


def decode_message_packet(
    packet: bytes,
) -> dict[str, object]:
    header_format = "!BBI"
    header_size = struct.calcsize(header_format)

    if len(packet) < header_size:
        raise ValueError("Packet is smaller than its header")

    header = packet[:header_size]
    payload = packet[header_size:]

    version, message_type, payload_length = struct.unpack(
        header_format,
        header,
    )

    if version != 1:
        raise ValueError("Unsupported protocol version")

    if message_type != 1:
        raise ValueError("Unsupported message type")

    if len(payload) != payload_length:
        raise ValueError("Payload length mismatch")

    json_text = payload.decode("utf-8")
    message = json.loads(json_text)

    if not isinstance(message, dict):
        raise ValueError("Expected a JSON object")

    return message


def demonstrate_message_packet() -> None:
    print("\n--- PRACTICAL MESSAGE PACKET ---")

    message: dict[str, object] = {
        "service": "api-01",
        "status": "HEALTHY",
        "message": "Service opérationnel",
    }

    packet = create_message_packet(message)

    header_size = struct.calcsize("!BBI")
    header = packet[:header_size]
    payload = packet[header_size:]

    print(f"Original message: {message}")
    print(f"Header size: {header_size} bytes")
    print(f"Header bytes: {header.hex(' ')}")
    print(f"Payload size: {len(payload)} bytes")
    print(f"Total packet size: {len(packet)} bytes")
    print(f"Payload bytes: {payload}")

    restored_message = decode_message_packet(packet)

    print(f"Restored message: {restored_message}")

    print(
        "Round-trip successful:",
        message == restored_message,
    )

    print("\n--- INVALID PACKET VALIDATION ---")

    truncated_packet = packet[:-1]

    try:
        decode_message_packet(truncated_packet)
    except ValueError as error:
        print(f"Invalid packet rejected: {error}")


def main() -> None:
    demonstrate_implicit_conversion()
    demonstrate_explicit_conversion()
    demonstrate_numeric_base_conversion()
    demonstrate_conversion_failures()
    demonstrate_collection_conversion()
    demonstrate_unicode_code_points()
    demonstrate_bytes_objects()
    demonstrate_bytearray_objects()
    demonstrate_text_encoding()
    demonstrate_text_decoding()
    demonstrate_encoding_errors()
    demonstrate_hexadecimal_conversion()
    demonstrate_integer_byte_conversion()
    demonstrate_binary_structures()
    demonstrate_base64_encoding()
    demonstrate_json_serialization()
    demonstrate_message_packet()


if __name__ == "__main__":
    main()
