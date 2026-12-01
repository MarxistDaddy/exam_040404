def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    installed = []
    line = []
    while True:
        for name in sorted(packages):                  # alphabetical
            if name in installed or name in line:
                continue
            ready = True
            for dep in packages[name]:
                if dep in packages and dep not in installed:
                    ready = False                      # still waiting for a dep
            if ready:
                line.append(name)                      # join the line
        if not line:                                   # nobody waiting -> done
            break
        installed.append(line.pop(0))                  # install the first in line
    if len(installed) != len(packages):                # someone stuck -> cycle
        return []
    return installed


print(package_dependency_resolver({"app": ["database"], "database": ["driver"], "driver": []}))  # Expected: ["driver", "database", "app"]
print(package_dependency_resolver({"A": [], "B": ["A"], "C": ["A", "B"]}))  # Expected: ["A", "B", "C"]
print(package_dependency_resolver({}))  # Expected: []
print(package_dependency_resolver({"X": ["Y"], "Y": ["X"]}))  # Expected: []
print(package_dependency_resolver({"web": [], "api": [], "frontend": ["web"], "backend": ["api"]}))  # Expected: ["api", "web", "backend", "frontend"]

