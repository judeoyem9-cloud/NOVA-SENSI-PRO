[name]
android.sdk_path = /usr/local/lib/android/sdk
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.accept_sdk_license = True

title = NOVA SENSI PRO
package.name = novasensipro
package.domain = org.nova
source.dir = .
source.include_exts = py,txt
version = 1.0

requirements = python3,kivy
orientation = portrait
fullscreen = 0

[buildozer]
log_level = 2
warn_on_root = 1

