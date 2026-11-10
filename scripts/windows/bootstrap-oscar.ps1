# Copyright 2026 OSCAR-UI contributors
# SPDX-License-Identifier: Apache-2.0
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$ReleaseConfig = Get-Content "$Root/src/main/resources/release.properties" -Raw | ConvertFrom-StringData
$Version = '3.7.8'
$Commit = 'd7fe83035ffa8b5017893c60d09981cdebc010c9'
$Sha256 = '5a3062c1a313d448c74002e6a18e6d561f5813a78bffab4ecd65723013e5fc76'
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
