param(
[string]$Root = "C:\hosting\nkomigbo_hosting",
[string]$TemplatePath = "",
[switch]$Apply
)

$snippet = @"

<section class="border rounded-3 p-4 mb-4" aria-label="Ọdịnàlà Core Cycles">
<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-2">
<h2 class="h5 mb-0">Core Cycles &amp; Calendars</h2>
<div class="d-flex flex-wrap gap-2">
  <a class="btn btn-sm btn-outline-primary" href="/subjects/odinala/four-day-week/">Four-Day Week (Ìzù)</a>
  <a class="btn btn-sm btn-outline-primary" href="/subjects/odinala/moon-phases/">Moon Phases &amp; Ọnwa</a>
</div>
</div>
<p class="small text-muted mb-2">
Explore elemental market-day monographs or naked-eye lunar observation and its sub-pages.
</p>
<div class="d-flex flex-wrap gap-2 small">
<a href="/subjects/odinala/moon-phases/significance/">Significance</a>
<span class="text-muted">·</span>
<a href="/subjects/odinala/moon-phases/vocations/">Vocations</a>
</div>
</section>
"@

if ($TemplatePath) {
$candidates = @(Get-Item -Path (Join-Path $Root $TemplatePath) -ErrorAction SilentlyContinue)
} else {
$candidates = Get-ChildItem -Path (Join-Path $Root "subjects\templates") -Recurse -Filter "*.html" |
    Where-Object { $_.Name -match "subject_detail|subject_hub|detail\.html$" -and $_.FullName -notmatch "four_day_week|moon_phases" }
}

if (-not $candidates) {
Write-Host "No template matched. Pass -TemplatePath 'subjects\\templates\\...' from the Django shell check." -ForegroundColor Yellow
return
}

foreach ($file in $candidates) {
$raw = Get-Content -Path $file.FullName -Raw
$hasFour = $raw -match "/subjects/odinala/four-day-week/"
$hasMoon = $raw -match "/subjects/odinala/moon-phases/"
if ($hasFour -and $hasMoon) {
    Write-Host "SKIP (already has both): $($file.FullName)" -ForegroundColor DarkGray
    continue
}
if ($raw -match "</main>") {
    $updated = [regex]::Replace($raw, "</main>", "$snippet`r`n</main>", 1)
} elseif ($raw -match "{%\s*endblock\s*%}") {
    $updated = [regex]::Replace($raw, "{%\s*endblock\s*%}", "$snippet`r`n{% endblock %}", 1)
} else {
    Write-Host "SKIP (no </main> or endblock): $($file.FullName)" -ForegroundColor Yellow
    continue
}
if ($Apply) {
    Set-Content -Path $file.FullName -Value $updated -Encoding UTF8
    Write-Host "UPDATED: $($file.FullName)" -ForegroundColor Green
} else {
    Write-Host "WOULD UPDATE: $($file.FullName) (hasFour=$hasFour, hasMoon=$hasMoon)" -ForegroundColor Cyan
}
}
