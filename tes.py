def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    installed = []
    line = []

    while True:
        for name in sorted(packages):
            if name in line or name in installed:
                continue

            ready = True
            for dep in packages[name]:
                if dep in packages and dep not in installed:
                    ready = False

            if ready:
                line.append(name)

        if not line:
            break

        installed.append(line.pop(0))

    if len(installed) != len(packages):
            return []

    return installed






print(package_dependency_resolver({"app": ["database"], "database": ["driver"], "driver": []}))  # Expected: ["driver", "database", "app"]
print(package_dependency_resolver({"A": [], "B": ["A"], "C": ["A", "B"]}))  # Expected: ["A", "B", "C"]
print(package_dependency_resolver({}))  # Expected: []
print(package_dependency_resolver({"X": ["Y"], "Y": ["X"]}))  # Expected: []
print(package_dependency_resolver({"web": [], "api": [], "frontend": ["web"], "backend": ["api"]}))  # Expected: ["api", "web", "backend", "frontend"]


