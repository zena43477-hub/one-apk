[app]
title = Penguin
icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/presplash.png
presplash.color = #33B5FF
package.name = buttontest
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,jpeg,ogg,wav,mp3,txt
version = 1.0.0
requirements = python3==3.10.12,hostpython3==3.10.12,pygame,pgzero
orientation = portrait
fullscreen = 1
android.archs = arm64-v8a
android.api = 36
android.minapi = 24
android.accept_sdk_license = True
android.release_artifact = aab
android.debug_artifact = apk
[buildozer]
log_level = 2
warn_on_root = 1
