[app]
title = MarketRashiV2
package.name = marketrashiv2
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ephe,dat
source.include_patterns = sweph/,core/,export/,gui/,report/*

version = 1.0.0

requirements = python3,kivy==2.3.0,numpy,plyer,setuptools,wheel,cython

orientation = portrait
fullscreen = 0

android.add_assets = sweph

[buildozer]
log_level = 2
warn_on_root = 0

[android]
android.api = 33
android.minapi = 21
android.sdk = 33

android.ndk_version = 25.1.8937393
android.build_tools = 33.0.2

android.sdk_path = /root/.buildozer/android/platform/android-sdk
android.ndk_path = /root/.buildozer/android/platform/android-ndk-r25b
android.skip_update = True
android.accept_sdk_license = True

android.archs = arm64-v8a

p4a.branch = 2024.01.21
p4a.bootstrap = sdl2

android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

android.gradle_args = -Xmx2048m

android.enable_androidx = True