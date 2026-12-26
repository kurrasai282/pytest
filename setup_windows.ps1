$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
foreach ($app in @("app1_users", "app2_calculator", "app3_products", "app4_monitoring", "app5_gateway")) {
    Write-Host "Setting up $app"
    python -m venv "$app/.venv"
    if ($LASTEXITCODE -ne 0) { throw "Could not create virtual environment for $app" }
    & "$app/.venv/Scripts/python.exe" -m pip install -r "$app/requirements.txt" -e ./shared_package
    if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed for $app" }
}
Write-Host "Ready. See README.md to run the APIs."
