# Run Streamlit app using the project's venv (no need to activate)
$venvPython = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $venvPython)) {
    Write-Host "Creating venv..."
    python -m venv .venv
    & $venvPython -m pip install -r requirements.txt
}
& $venvPython -m streamlit run app.py
