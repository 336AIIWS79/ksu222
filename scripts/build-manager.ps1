param(
    [string]$Root = 'C:\aiwsbuild',
    [string]$Sdk = 'C:\aiiiitkki-build\android-sdk',
    [string]$Jdk = 'C:\Java\jdk21.0.13_0',
    [string]$Task = 'assembleRelease'
)
$ErrorActionPreference = 'Continue'
$env:JAVA_HOME = $Jdk
$env:ANDROID_HOME = $Sdk
$env:ANDROID_SDK_ROOT = $Sdk
$env:PATH = "$Jdk\bin;$env:PATH"
$repo = Join-Path $Root 'src\KernelSU-3.3.1\manager'
$sign = @{}
Get-Content (Join-Path $Root 'keys\signing.properties') | ForEach-Object { if ($_ -match '^([A-Z_]+)=(.*)$') { $sign[$Matches[1]] = $Matches[2] } }
$log = Join-Path $Root 'build\logs\manager-build.log'
Set-Location $repo
$argsList = @($Task, '--no-daemon', '--console=plain', "-PKSU_NAME=AIIWSovoeSU", "-PKSU_PACKAGE_NAME=com.aiwsvoe.su")
foreach ($k in 'KEYSTORE_FILE','KEYSTORE_PASSWORD','KEY_ALIAS','KEY_PASSWORD') { $argsList += "-P$k=$($sign[$k])" }
"gradle args: $($argsList -replace 'PASSWORD=.*','PASSWORD=***' -join ' ')" | Write-Host
& "$repo\gradlew.bat" @argsList 2>&1 | Tee-Object -FilePath $log | Select-Object -Last 30
Write-Host "GRADLE_EXIT=$LASTEXITCODE"
Get-ChildItem (Join-Path $repo 'app\build\outputs\apk\release') -ErrorAction SilentlyContinue | Select-Object Name,Length,LastWriteTime
