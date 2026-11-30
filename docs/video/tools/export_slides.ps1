$root = Resolve-Path (Join-Path $PSScriptRoot '..\..')
$out = Join-Path $PSScriptRoot '..\work\slides'
if (Test-Path $out) { Remove-Item $out -Recurse -Force }
New-Item -ItemType Directory $out | Out-Null
$f = Get-ChildItem $root -Filter '*.pptx' | Select-Object -First 1
$p = New-Object -ComObject PowerPoint.Application
$pr = $p.Presentations.Open($f.FullName, 1, 0, 0)
$pr.Export((Resolve-Path $out).Path, 'PNG', 1920, 1080)
$pr.Close(); $p.Quit()
