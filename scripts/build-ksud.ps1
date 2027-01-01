param([string]$Root='C:\aiwsbuild',[string]$Sdk='C:\aiiiitkki-build\android-sdk',[string]$CargoHome='C:\aiiiitkki-build\cargo',[string]$RustupHome='C:\aiiiitkki-build\rustup',[string]$TargetDir='C:\aiws-target',[string]$Mingw='C:\aiiiitkki-build\mingw\mingw64\bin')
$ErrorActionPreference='Continue'
$ndk="$Sdk\ndk\29.0.14206865"
$env:CARGO_HOME=$CargoHome; $env:RUSTUP_HOME=$RustupHome; $env:CARGO_TARGET_DIR=$TargetDir
$env:ANDROID_NDK_HOME=$ndk; $env:ANDROID_NDK_ROOT=$ndk; $env:LIBCLANG_PATH="$ndk\toolchains\llvm\prebuilt\windows-x86_64\bin"
$env:KSU_PACKAGE_NAME='com.aiwsvoe.su'; $env:PATH="$Mingw;$CargoHome\bin;$ndk\toolchains\llvm\prebuilt\windows-x86_64\bin;$env:PATH"
Set-Location "$Root\src\KernelSU-3.3.1\userspace\ksud"
& "$CargoHome\bin\cargo.exe" ndk -t arm64-v8a --platform 31 build --release --offline
if($LASTEXITCODE -ne 0){ throw "ksud build failed: $LASTEXITCODE" }
$dst="$Root\src\KernelSU-3.3.1\target\aarch64-linux-android\release"; New-Item -ItemType Directory -Force -Path $dst | Out-Null
Copy-Item "$TargetDir\aarch64-linux-android\release\ksud" "$dst\ksud" -Force
Write-Host "ksud built: $dst\ksud"
