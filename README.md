# AutoForge demo target

This deliberately small repository template is used for local end-to-end simulation. Copy the
directory elsewhere, initialize Git, and point a repository catalog entry to the new directory.

```powershell
Copy-Item -Recurse examples/demo-target ../autoforge-demo-target
Set-Location ../autoforge-demo-target
git init -b main
git add .
git commit -m "Initial demo target"
python -m pytest
```

The project exposes a stable verification command (`python -m pytest`) and contains no deployment
or external-service dependency.

## Usage

`divide()` divides one number by another:

- `numerator`: the number to be divided.
- `denominator`: the number to divide by.
- Returned quotient: the result produced by `divide()`.
