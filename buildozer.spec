[app]
# Общие
title = Барни Пиксельный
package.name = barneypixel
package.domain = com.barneypixel
source.dir = .
source.include_exts = py,txt,png
version = 8.16
requirements = python3,kivy
orientation = portrait
fullscreen = 0

# Ресурсы (сгенерирую отдельно)
icon.filename = icon.png
presplash.filename = icon.png

# Android
android.api = 31
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True

# Разрешения не нужны: голос идёт через системный TTS без прав
android.permissions =

[buildozer]
log_level = 2
warn_on_root = 1
