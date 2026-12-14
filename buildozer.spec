[app]

# Title of your application
title = Battle Warfield

# Package name
package.name = battlewarfield

# Package domain (needed for android/ios packaging)
package.domain = org.khanduri

# Source code where the main.py live
source.dir = .

# Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,jpeg,kv,atlas,mp3,wav,ogg,ttf,json,txt

# Application versioning
version = 1.0

# Application requirements
requirements = python3,kivy==2.3.0,pillow

# Supported orientation (one of landscape, sensorLandscape, portrait or all)
orientation = landscape

# Indicate if the application should be fullscreen or not
fullscreen = 1

# Android specific
android.api = 34
android.minapi = 21
android.ndk = 25b
android.build_tools = 34.0.0

# Automatically accept SDK license agreements
android.accept_sdk_license = True

# Allow Buildozer to download and update SDK tools
android.skip_update = False

# The Android archs to build for
android.archs = arm64-v8a, armeabi-v7a

# Enable Android auto backup feature
android.allow_backup = True

# python-for-android branch to use
p4a.branch = master

[buildozer]

# Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# Display warning if buildozer is run as root (0 = False, 1 = True)
warn_on_root = 1
