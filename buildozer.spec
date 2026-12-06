[app]

# Название приложения на экране телефона
title = Counter App

# Имя пакета (только латинские буквы, цифры и точки)
package.name = counterapp
package.domain = org.example

# Исходный код
source.dir = .
source.include_exts = py,png,jpg,kv,atlas

# Версия приложения
version = 0.1

# Зависимости Python внутри APK
requirements = python3,kivy,setuptools

# Ориентация экрана (portrait, landscape или all)
orientation = portrait

# Полноэкранный режим (0 — со статус-баром, 1 — полный экран)
fullscreen = 0

# Целевая архитектура Android
android.archs = arm64-v8a

# Разрешить автоматическую загрузку SDK/NDK в CI
android.accept_sdk_license = True

[buildozer]

# Уровень логов (0, 1 или 2)
log_level = 2

# Показывать предупреждения при запуске от root/в контейнере
warn_on_root = 1
android.api = 33
android.minapi = 21
android.ndk = 25b
android.build_tools_version = 33.0.2
