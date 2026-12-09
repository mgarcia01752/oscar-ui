# Copyright 2026 OSCAR-UI contributors
# SPDX-License-Identifier: Apache-2.0
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$ReleaseConfig = Get-Content "$Root/src/main/resources/release.properties" -Raw | ConvertFrom-StringData
$Version = '3.8.5'
$Commit = '6bddc8bb63ce1d1eb9bd3c7c576493321574ef08'
$Sha256 = 'dc552e70c1b4a77fa9a6707a442ad2bca62ccccefe4209a621d5999f9412ba9e'
$Release = "$Root/.tools/oscar-$Version"
New-Item -ItemType Directory -Force -Path $Release | Out-Null
Invoke-WebRequest -Uri ($ReleaseConfig['github.web'] + "/" + $ReleaseConfig['oscar.repository'] + "/releases/download/v$Version/oscar-thin.jar") -OutFile "$Release/oscar-thin.jar.download"
if ((Get-FileHash "$Release/oscar-thin.jar.download" -Algorithm SHA256).Hash -ne $Sha256) {
    throw 'Oscar release checksum mismatch'
}
Move-Item -Force "$Release/oscar-thin.jar.download" "$Release/oscar-thin.jar"
foreach ($Name in @('LICENSE', 'NOTICE')) {
    Invoke-WebRequest -Uri ($ReleaseConfig['github.raw'] + "/" + $ReleaseConfig['oscar.repository'] + "/$Commit/$Name") -OutFile "$Release/$Name"
}
& "$Root/mvnw.cmd" -B "-Dmaven.repo.local=$Root/.m2" -f "$Root/pom.xml" install:install-file "-Dfile=$Release/oscar-thin.jar"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
