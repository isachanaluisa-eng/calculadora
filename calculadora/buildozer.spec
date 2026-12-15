[app]
title = Calculadora
package.name = calculadora
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas
source.exclude_dirs = .git, .github, .buildozer, bin, __pycache__
version = 1.0
requirements = python3,kivy==2.3.0,kivymd==1.2.0,materialyoucolor==2.0.9,exceptiongroup,asyncgui,asynckivy,pillow
orientation = portrait
fullscreen = 0

icon.filename = %(source.dir)s/assets/icon.png
presplash.filename = %(source.dir)s/assets/presplash.png
android.presplash_color = #FFFFFF
icon.adaptive_foreground.filename = %(source.dir)s/assets/icon_fg.png
icon.adaptive_background.filename = %(source.dir)s/assets/icon_bg.png

android.api = 34
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.build_tools_version = 34.0.0
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.allow_backup = True

p4a.branch = master
p4a.commit = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
