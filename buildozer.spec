[app]
title = Calculadora
package.name = calculadora
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas
version = 0.1
requirements = python3==3.11.5,hostpython3==3.11.5,kivy==2.3.0,kivymd==1.2.0,pillow,requests
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/icono.jpeg

android.api = 34
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a
android.accept_sdk_license = True
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
