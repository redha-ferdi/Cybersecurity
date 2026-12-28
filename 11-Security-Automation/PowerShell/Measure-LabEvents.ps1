# Author: Redha Ferdi | Brand: pinkred | 2026
param([Parameter(Mandatory=$true)][string]$Path)
$ErrorActionPreference = 'Stop'
Import-Csv -LiteralPath $Path | Group-Object event_type | Sort-Object Count -Descending | Select-Object Name,Count
