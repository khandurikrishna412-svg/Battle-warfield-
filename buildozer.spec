[app]

title = Battlefield 2D
package.name = battlefield2d
package.domain = com.battlefield

source.dir = .
source.include_exts = py,txt,png,jpg,jpeg,ogg,mp3,wav

version = 1.0.0

orientation = landscape
fullscreen = 1

requirements = python3==3.10.12,pygame,plyer,pyjnius

android.permissions = INTERNET,VIBRATE
android.api = 35
android.minapi = 23
android.archs = arm64-v8a

p4a.bootstrap = sdl2
android.skip_update = True
[buildozer]

log_level = 2
warn_on_root = 1
