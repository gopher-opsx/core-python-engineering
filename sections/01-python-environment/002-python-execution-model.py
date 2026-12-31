import ast
import dis
import sys
from types import CodeType


SOURCE_CODE = """
price = 100
quantity = 3
total = price * quantity
print(total)
"""


def inspect_runtime() -> None:
    print("\n--- PYTHON RUNTIME ---")
    print(f"Implementation: {sys.implementation.name}")
    print(f"Version: {sys.version.split()[0]}")
    print(f"Executable: {sys.executable}")


def parse_source(source: str) -> ast.Module:
    print("\n--- ABSTRACT SYNTAX TREE ---")

    syntax_tree = ast.parse(source)

    print(ast.dump(syntax_tree, indent=4))

    return syntax_tree


def compile_source(syntax_tree: ast.Module) -> CodeType:
    print("\n--- COMPILED CODE OBJECT ---")

    code_object = compile(
        syntax_tree,
        filename="<lesson-002>",
        mode="exec",
    )

    print(f"Object type: {type(code_object).__name__}")
    print(f"Constants: {code_object.co_consts}")
    print(f"Names: {code_object.co_names}")
    print(f"Bytecode: {code_object.co_code.hex(' ')}")

    return code_object


def inspect_bytecode(code_object: CodeType) -> None:
    print("\n--- BYTECODE DISASSEMBLY ---")

    dis.dis(code_object)


def execute_code(code_object: CodeType) -> None:
    print("\n--- PROGRAM EXECUTION ---")

    namespace: dict[str, object] = {}

    exec(code_object, namespace)

    print("\n--- FINAL PROGRAM STATE ---")

    for name in code_object.co_names:
        if name in namespace:
            print(f"{name} = {namespace[name]}")


def main() -> None:
    inspect_runtime()

    print("\n--- PYTHON SOURCE CODE ---")
    print(SOURCE_CODE.strip())

    syntax_tree = parse_source(SOURCE_CODE)

    code_object = compile_source(syntax_tree)

    inspect_bytecode(code_object)

    execute_code(code_object)


if __name__ == "__main__":
    main()
