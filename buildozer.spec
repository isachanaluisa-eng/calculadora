
[app]

title = Calculadora
package.name = calculadora
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,ttf
source.exclude_dirs = tests,bin,venv,.venv,__pycache__

version = 0.1

# Librerías de la aplicación
requirements = python3,kivy==2.1.0,kivymd==0.104.2,pillow

# Imagen de inicio e icono
presplash.filename = %(source.dir)s/calcu.png
icon.filename = %(source.dir)s/calcu.png

orientation = portrait
fullscreen = 0

# Android
android.api = 35
android.minapi = 23
android.build_tools_version = 35.0.0
android.archs = arm64-v8a,armeabi-v7a

# No indicar android.sdk_path:
# Buildozer utilizará su carpeta SDK habitual.

# El workflow instala las herramientas antes de compilar
android.skip_update = True
android.accept_sdk_license = True

android.allow_backup = True
android.debug_artifact = apk


[buildozer]

log_level = 2
warn_on_root = 1

build_dir = .buildozer
bin_dir = bin
