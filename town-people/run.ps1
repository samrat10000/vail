$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    New-Item -ItemType Directory -Force -Path 'models','out' | Out-Null
    & blender -t 8 -b --python-exit-code 1 -P film/cast.py -- Ren Rika Jun Noa Kei
    if ($LASTEXITCODE) { throw 'Cast build failed' }
    foreach ($script in 'film/props.py','film/check.py') {
        & blender -t 8 -b --python-exit-code 1 -P $script
        if ($LASTEXITCODE) { throw "$script failed" }
    }
} finally { Pop-Location }

