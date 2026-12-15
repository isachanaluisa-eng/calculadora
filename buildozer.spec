[app]
title = Calculadora
package.name = calculadora
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,ttf
source.exclude_dirs = tests,bin,venv,.venv,__pycache__,.github,.buildozer
version = 0.1

# kivymd 1.2.0 es la version cuya API usa tu codigo (MDScrollView, icon_color, "H4"...)
requirements = python3==3.11.5,hostpython3==3.11.5,kivy==2.3.0,kivymd==1.2.0,pillow

# Descomenta solo si calcu.png existe en el repositorio
#icon.filename = %(source.dir)s/calcu.png
#presplash.filename = %(source.dir)s/calcu.png

orientation = portrait
fullscreen = 0

android.api = 34
android.minapi = 24
android.ndk = 25b
android.build_tools_version = 34.0.0
android.archs = arm64-v8a
android.accept_sdk_license = True
android.allow_backup = True
android.debug_artifact = apk

# Version estable de python-for-android compatible con Python 3.11 + Kivy 2.3.0 + NDK 25b
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 0
