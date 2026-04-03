# Get the directory of the script
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# Check if .env exists
if (-not (Test-Path "$ScriptDir\.env")) {
    Write-Host "Error: .env file not found. Please create it from .env.example" -ForegroundColor Red
    exit
}

# Install requirements if needed
Write-Host "Checking dependencies..." -ForegroundColor Cyan
pip install -r "$ScriptDir\requirements.txt" --quiet

# Run the bot
Write-Host "Starting ChatOps Bot..." -ForegroundColor Green
python "$ScriptDir\src\main.py"
