current_stack = {
    "fastapi": "^0.68.0",
    "uvicorn": "~0.15.0",
    "pandas": "^1.3.0",
    "python": "3.9"
}

def clean_dependencies(stack: dict[str, str]) -> dict[str, str]:
    # 1. Create an empty dictionary for the results
    # 2. Loop through the stack.items()
    # 3. If the key is "python", keep the version as is
    # 4. Otherwise, remove "^" or "~" using .removeprefix()
    # 5. Merge the new data into your results dictionary using |
    results = {}

    for package, version in stack.items():
        if package == "python":
            clean_version = version
        else:
            clean_version = version.removeprefix("^").removeprefix("~")
        results |= {package: clean_version}
    return results

print(clean_dependencies(current_stack))


# Expected Output:
# {"fastapi": "0.68.0", "uvicorn": "0.15.0", "pandas": "1.3.0", "python": "3.9"}