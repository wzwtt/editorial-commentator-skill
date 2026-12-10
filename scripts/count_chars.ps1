# Counts non-whitespace characters of an article body (text before the
# "主要事实出处" / "事实核查" reference section marker).
#
# Usage:
#   powershell -ExecutionPolicy Bypass -File count_chars.ps1 -Path "article.md"
#   powershell -ExecutionPolicy Bypass -File count_chars.ps1 -Path "article.md" -Min 1500 -Max 2500
#
# -Min/-Max default to 2000/3000. Output: the character count, plus a
# WARNING line when the count falls outside the target range.

param(
    [Parameter(Mandatory = $true)]
    [string]$Path,
    [int]$Min = 2000,
    [int]$Max = 3000
)

$raw = Get-Content -Raw -Encoding UTF8 $Path
$idx = $raw.IndexOf("主要事实出处")
if ($idx -lt 0) {
    $idx = $raw.IndexOf("事实核查")
}
if ($idx -lt 0) {
    $body = $raw
} else {
    $body = $raw.Substring(0, $idx)
}
$count = ($body -replace "\s", "").Length

Write-Output $count
if ($count -lt $Min -or $count -gt $Max) {
    Write-Output "WARNING: $count outside the $Min-$Max character target"
}