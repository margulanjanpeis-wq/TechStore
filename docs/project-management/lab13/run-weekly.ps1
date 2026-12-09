param([string]$Start, [switch]$Scheduled)
$ErrorActionPreference = 'Stop'
if (-not $Start) {
    $day = [DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(5)).Date
    $offset = (([int]$day.DayOfWeek + 6) % 7) + 7
    $Start = $day.AddDays(-$offset).ToString('yyyy-MM-dd')
}
$output = if ($Scheduled) {
    Join-Path $env:LOCALAPPDATA 'TechStore/Lab13/Drafts'
} else {
    Join-Path $PSScriptRoot 'reports'
}
$env:PYTHONUTF8 = '1'
Push-Location (Join-Path $PSScriptRoot '../../..')
try {
    python -B "$PSScriptRoot/collect_data.py" $Start --output-dir $output
    if ($LASTEXITCODE) { throw 'Деректер жиналмады' }
    python -B "$PSScriptRoot/generate_report.py" (Join-Path $output "$Start.json")
    if ($LASTEXITCODE) { throw 'Есеп жасалмады' }
} finally { Pop-Location }
