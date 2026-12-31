import unicodedata


def demonstrate_string_creation() -> None:
    print("\n--- STRING CREATION ---")

    single_quoted = "Python"
    double_quoted = "Python Engineering"
    multiline = """Server: app-server-01
Status: Running"""

    empty = ""

    print(f"Single quoted: {single_quoted}")
    print(f"Double quoted: {double_quoted}")
    print(f"Multiline:\n{multiline}")
    print(f"Empty string: {empty!r}")
    print(f"Type: {type(single_quoted).__name__}")
    print(f"Length: {len(single_quoted)}")


def demonstrate_indexing() -> None:
    print("\n--- STRING INDEXING ---")

    language = "Python"

    first = language[0]
    second = language[1]
    last = language[-1]
    second_last = language[-2]

    print(f"Original: {language}")
    print(f"First character: {first}")
    print(f"Second character: {second}")
    print(f"Last character: {last}")
    print(f"Second last character: {second_last}")


def demonstrate_slicing() -> None:
    print("\n--- STRING SLICING ---")

    hostname = "app-server-01"

    prefix = hostname[:3]
    service = hostname[4:10]
    identifier = hostname[-2:]
    every_second = hostname[::2]
    reversed_string = hostname[::-1]

    print(f"Original: {hostname}")
    print(f"Prefix: {prefix}")
    print(f"Service: {service}")
    print(f"Identifier: {identifier}")
    print(f"Every second character: {every_second}")
    print(f"Reversed: {reversed_string}")
    print(f"Out-of-range slice: {hostname[:100]}")


def demonstrate_string_immutability() -> None:
    print("\n--- STRING IMMUTABILITY ---")

    original = "python"
    shared = original

    modified = original.upper()

    print(f"Original: {original}")
    print(f"Modified: {modified}")
    print(f"Shared reference: {shared}")

    print(f"Original is shared: {original is shared}")
    print(f"Original is modified: {original is modified}")

    original = "P" + original[1:]

    print(f"Reassigned original: {original}")
    print(f"Shared reference: {shared}")


def demonstrate_string_operations() -> None:
    print("\n--- STRING OPERATIONS ---")

    environment = "production"
    service = "api"

    combined = environment + "-" + service
    separator = "=" * 40

    print(separator)
    print(f"Combined: {combined}")
    print(f"Contains 'api': {'api' in combined}")
    print(f"Contains 'database': {'database' in combined}")
    print(f"Length: {len(combined)}")
    print(separator)


def demonstrate_case_conversion() -> None:
    print("\n--- CASE CONVERSION ---")

    message = "python ENGINEERING"

    print(f"Original: {message}")
    print(f"Uppercase: {message.upper()}")
    print(f"Lowercase: {message.lower()}")
    print(f"Title case: {message.title()}")
    print(f"Capitalized: {message.capitalize()}")
    print(f"Swapped case: {message.swapcase()}")

    first = "Straße"
    second = "STRASSE"

    print(f"Lowercase comparison: {first.lower() == second.lower()}")
    print(f"Casefold comparison: {first.casefold() == second.casefold()}")


def demonstrate_whitespace_processing() -> None:
    print("\n--- WHITESPACE PROCESSING ---")

    raw = "   production-api   "

    print(f"Original: {raw!r}")
    print(f"Strip: {raw.strip()!r}")
    print(f"Left strip: {raw.lstrip()!r}")
    print(f"Right strip: {raw.rstrip()!r}")

    filename = "report.csv"

    print(f"Remove suffix: {filename.removesuffix('.csv')}")

    hostname = "prod-api-01"

    print(f"Remove prefix: {hostname.removeprefix('prod-')}")


def demonstrate_search_and_replacement() -> None:
    print("\n--- SEARCH AND REPLACEMENT ---")

    message = "ERROR: database connection failed"

    position = message.find("database")
    missing = message.find("network")
    updated = message.replace("ERROR", "WARNING")

    print(f"Original: {message}")
    print(f"Database position: {position}")
    print(f"Missing position: {missing}")
    print(f"Starts with ERROR: {message.startswith('ERROR')}")
    print(f"Ends with failed: {message.endswith('failed')}")
    print(f"Replacement: {updated}")
    print(f"Occurrences of 'a': {message.count('a')}")


def demonstrate_split_and_join() -> None:
    print("\n--- SPLIT AND JOIN ---")

    configuration = "production,api,8080"

    parts = configuration.split(",")
    environment, service, port = parts

    joined = " | ".join(parts)

    print(f"Original: {configuration}")
    print(f"Split result: {parts}")
    print(f"Environment: {environment}")
    print(f"Service: {service}")
    print(f"Port: {port}")
    print(f"Joined: {joined}")

    log_entry = "level=ERROR"

    key, separator, value = log_entry.partition("=")

    print(f"Partition key: {key}")
    print(f"Partition separator: {separator}")
    print(f"Partition value: {value}")

    multiline = "server-01\nserver-02\nserver-03"

    print(f"Split lines: {multiline.splitlines()}")


def demonstrate_string_validation() -> None:
    print("\n--- STRING VALIDATION ---")

    print(f"Alphabetic: {'Python'.isalpha()}")
    print(f"Alphanumeric: {'Server01'.isalnum()}")
    print(f"Decimal digits: {'8080'.isdecimal()}")
    print(f"Digits: {'²'.isdigit()}")
    print(f"Numeric: {'½'.isnumeric()}")
    print(f"Whitespace: {'   '.isspace()}")
    print(f"ASCII: {'Python'.isascii()}")
    print(f"Valid identifier: {'server_name'.isidentifier()}")
    print(f"Invalid identifier: {'server-name'.isidentifier()}")

    print(f"Superscript isdecimal: {'²'.isdecimal()}")
    print(f"Fraction isdigit: {'½'.isdigit()}")


def demonstrate_escape_sequences() -> None:
    print("\n--- ESCAPE SEQUENCES ---")

    newline = "Server: api\nStatus: Running"
    tab = "Hostname\tStatus"
    quoted = 'Application status: "Running"'
    backslash = "C:\\logs\\application.log"

    print(newline)
    print(tab)
    print(quoted)
    print(f"Windows path: {backslash}")
    print(f"Newline representation: {newline!r}")


def demonstrate_raw_strings() -> None:
    print("\n--- RAW STRINGS ---")

    escaped_path = "C:\\logs\\application.log"
    raw_path = r"C:\logs\application.log"

    normal_text = "Line1\nLine2"
    raw_text = r"Line1\nLine2"

    print(f"Escaped path: {escaped_path}")
    print(f"Raw path: {raw_path}")
    print(f"Paths equal: {escaped_path == raw_path}")

    print(f"Normal text: {normal_text!r}")
    print(f"Raw text: {raw_text!r}")

    pattern = r"\d{4}-\d{2}-\d{2}"

    print(f"Regular expression pattern: {pattern}")


def demonstrate_unicode() -> None:
    print("\n--- UNICODE STRINGS ---")

    english = "Python"
    swedish = "Stockholm – Sverige"
    urdu = "پاکستان"
    emoji = "\U0001f680"

    print(f"English: {english}")
    print(f"Swedish: {swedish}")
    print(f"Urdu: {urdu}")
    print(f"Emoji: {emoji}")

    print(f"Urdu code points: {len(urdu)}")
    print(f"Emoji code points: {len(emoji)}")

    character = "A"

    code_point = ord(character)
    restored = chr(code_point)

    print(f"Character: {character}")
    print(f"Unicode code point: {code_point}")
    print(f"Restored character: {restored}")


def demonstrate_unicode_normalization() -> None:
    print("\n--- UNICODE NORMALIZATION ---")

    composed = "\u00e9"
    decomposed = "e\u0301"

    print(f"Composed: {composed}")
    print(f"Decomposed: {decomposed}")

    print(f"Composed length: {len(composed)}")
    print(f"Decomposed length: {len(decomposed)}")
    print(f"Direct equality: {composed == decomposed}")

    normalized = unicodedata.normalize("NFC", decomposed)

    print(f"Normalized length: {len(normalized)}")
    print(f"Normalized equality: {composed == normalized}")


def demonstrate_formatting_methods() -> None:
    print("\n--- STRING FORMATTING METHODS ---")

    hostname = "app-server-01"
    port = 8080
    utilization = 78.456

    legacy = "Host: %s, Port: %d" % (hostname, port)

    format_method = "Host: {}, Port: {}".format(
        hostname,
        port,
    )

    named_format = "Host: {host}, Port: {port}".format(
        host=hostname,
        port=port,
    )

    modern = f"Host: {hostname}, Port: {port}"

    print(f"Percent formatting: {legacy}")
    print(f"Format method: {format_method}")
    print(f"Named formatting: {named_format}")
    print(f"F-string: {modern}")

    print(f"Utilization: {utilization:.2f}%")
    print(f"Debug expression: {utilization=}")


def demonstrate_numeric_formatting() -> None:
    print("\n--- NUMERIC FORMATTING ---")

    amount = 1234567.891
    ratio = 0.8125
    identifier = 42
    number = 255

    print(f"Two decimal places: {amount:.2f}")
    print(f"Thousands separator: {amount:,.2f}")
    print(f"Percentage: {ratio:.2%}")
    print(f"Zero padding: {identifier:05d}")
    print(f"Scientific notation: {amount:.2e}")

    print(f"Binary: {number:b}")
    print(f"Octal: {number:o}")
    print(f"Hexadecimal: {number:x}")
    print(f"Uppercase hexadecimal: {number:X}")
    print(f"Hexadecimal with prefix: {number:#x}")

    print(f"Positive sign: {42:+d}")
    print(f"Negative sign: {-42:+d}")


def demonstrate_alignment_and_padding() -> None:
    print("\n--- ALIGNMENT AND PADDING ---")

    service = "API"

    print(f"Left aligned:   |{service:<12}|")
    print(f"Right aligned:  |{service:>12}|")
    print(f"Center aligned: |{service:^12}|")
    print(f"Custom fill:    |{service:*^12}|")

    print(f"Left justify:   |{service.ljust(12)}|")
    print(f"Right justify:  |{service.rjust(12)}|")
    print(f"Center:         |{service.center(12)}|")

    print(f"Zero fill: {'42'.zfill(5)}")


def demonstrate_string_representations() -> None:
    print("\n--- STRING REPRESENTATIONS ---")

    message = "Hello\nPython"
    unicode_text = "Café"

    print(f"str(): {str(message)}")
    print(f"repr(): {repr(message)}")
    print(f"ascii(): {ascii(unicode_text)}")

    print(f"F-string str conversion: {message!s}")
    print(f"F-string repr conversion: {message!r}")
    print(f"F-string ASCII conversion: {unicode_text!a}")


def demonstrate_modern_f_strings() -> None:
    print("\n--- MODERN F-STRINGS ---")

    used = 26
    capacity = 32

    width = 12
    precision = 3

    utilization = used / capacity * 100

    print(f"Expression: {used / capacity * 100:.2f}%")
    print(f"Debug syntax: {utilization=}")
    print(f"Dynamic format: |{utilization:{width}.{precision}f}|")

    print(f"Literal braces: {{hostname}}")

    print(f"Nested quotation: {'production'.upper()}")

    print(
        f"""Multiline report:
Hostname: app-server-01
Utilization: {utilization:.2f}%"""
    )


def demonstrate_formatted_report() -> None:
    print("\n--- FORMATTED SERVER REPORT ---")

    hostname = "app-server-01"
    environment = "production"
    cpu_utilization = 68.75
    memory_utilization = 81.25
    requests = 1250000

    separator = "-" * 44

    print(separator)
    print(f"{'SERVER RESOURCE REPORT':^44}")
    print(separator)

    print(f"{'Hostname':<22}{hostname:>22}")
    print(f"{'Environment':<22}{environment:>22}")
    print(f"{'CPU utilization (%)':<22}{cpu_utilization:>22.2f}")
    print(f"{'Memory utilization (%)':<22}{memory_utilization:>22.2f}")
    print(f"{'Total requests':<22}{requests:>22,}")

    print(separator)


def main() -> None:
    demonstrate_string_creation()
    demonstrate_indexing()
    demonstrate_slicing()
    demonstrate_string_immutability()
    demonstrate_string_operations()
    demonstrate_case_conversion()
    demonstrate_whitespace_processing()
    demonstrate_search_and_replacement()
    demonstrate_split_and_join()
    demonstrate_string_validation()
    demonstrate_escape_sequences()
    demonstrate_raw_strings()
    demonstrate_unicode()
    demonstrate_unicode_normalization()
    demonstrate_formatting_methods()
    demonstrate_numeric_formatting()
    demonstrate_alignment_and_padding()
    demonstrate_string_representations()
    demonstrate_modern_f_strings()
    demonstrate_formatted_report()


if __name__ == "__main__":
    main()
