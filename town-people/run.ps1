param([int]$round,[string]$mode='girlturn')
$env:OMP_NUM_THREADS='4'
$env:OPENBLAS_NUM_THREADS='1'
$env:PYTHONDONTWRITEBYTECODE='1'
$env:TEMP=$PWD.Path
$env:TMP=$PWD.Path
while((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory -lt 1269532){Start-Sleep -Milliseconds 500}
$entry="film/girl.py"
$ErrorActionPreference='Stop'
New-Item -ItemType Directory -Force -Path 'out','models' | Out-Null
$p=Start-Process 'C:/Program Files/Blender Foundation/Blender 4.5/blender.exe' -ArgumentList "-b --factory-startup -t 5 --python-exit-code 1 -P $entry -- $round $mode" -WindowStyle Hidden -PassThru -RedirectStandardOutput "out/$round-$mode.log" -RedirectStandardError "out/$round-$mode.err"
$p.PriorityClass='Idle'
$p.WaitForExit()
Get-Content "out/$round-$mode.log" -Tail 14



if ($p.ExitCode -ne 0) {throw "Blender failed. Inspect out/$round-$mode.err"}
$python = "$HOME/.cache/vail/venv/Scripts/python.exe"
if (!(Test-Path $python)) {$python='python'}
foreach ($sheet in 'chin','all') {
  & $python film/turn_g.py $round $sheet
  if ($LASTEXITCODE -ne 0) { throw "Preview assembly failed" }
}
