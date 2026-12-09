param([string]$Start)
$ErrorActionPreference = 'Stop'
if (-not $Start) {
    $day = [DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(5)).Date
    $offset = (([int]$day.DayOfWeek + 6) % 7) + 7
    $Start = $day.AddDays(-$offset).ToString('yyyy-MM-dd')
}
$env:PYTHONUTF8 = '1'
Push-Location (Join-Path $PSScriptRoot '../../..')
try {
    python -B "$PSScriptRoot/collect_data.py" $Start
    if ($LASTEXITCODE) { throw 'Деректер жиналмады' }
    python -B "$PSScriptRoot/generate_report.py" "$PSScriptRoot/reports/$Start.json"
    if ($LASTEXITCODE) { throw 'Есеп жасалмады' }
} finally { Pop-Location }
