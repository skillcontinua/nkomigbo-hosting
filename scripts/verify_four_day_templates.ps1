param(
    [string]$BaseUrl = "http://127.0.0.1:8000"
)
$ErrorActionPreference = "Stop"
Set-Location "C:\hosting\nkomigbo_hosting"

python manage.py check

$templates = @(
    "subjects\templates\subjects\odinala\four_day_week\monograph_detail.html",
    "subjects\templates\subjects\odinala\four_day_week\afo\afo_overview.html",
    "subjects\templates\subjects\odinala\four_day_week\eke\eke_overview.html",
    "subjects\templates\subjects\odinala\four_day_week\nkwo\nkwo_overview.html",
    "subjects\templates\subjects\odinala\four_day_week\orie\orie_overview.html"
)
foreach ($tpl in $templates) {
    $content = Get-Content -Path $tpl -Raw
    $mainIdx = $content.IndexOf("<main")
    $incIdx  = $content.IndexOf("_enrichment_block.html")
    if ($mainIdx -lt 0 -or $incIdx -lt $mainIdx) { throw "$tpl : _enrichment_block.html outside <main>" }
    if ($content -notmatch "Verified Archive Extracts") { throw "$tpl : missing extracts section" }
    Write-Host "OK  $tpl" -ForegroundColor Green
}

$routes = @(
    "/subjects/odinala/four-day-week/",
    "/subjects/odinala/four-day-week/eke/",
    "/subjects/odinala/four-day-week/orie/",
    "/subjects/odinala/four-day-week/afo/",
    "/subjects/odinala/four-day-week/nkwo/",
    "/subjects/odinala/four-day-week/afo/monographs/sources/"
)
foreach ($route in $routes) {
    $resp = Invoke-WebRequest -Uri "$BaseUrl$route" -UseBasicParsing -TimeoutSec 10
    Write-Host "HTTP $($resp.StatusCode)  $route" -ForegroundColor Green
}
