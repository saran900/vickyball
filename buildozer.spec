[app]

# (str) Title of your application
title = Voice of Students

# (str) Package name
package.name = voiceofstudents

# (str) Package domain (unique identifier, reverse domain style)
package.domain = org.example

# (str) Source code folder
source.dir = .

# (list) Include file extensions in the app
source.include_exts = py,png,json

# (str) Application icon
icon.filename = logo.png

# (str) Supported orientation
orientation = portrait

# (list) Python modules and Kivy
requirements = python3,kivy

# (str) Version number
version = 0.1

# (str) Entry point (your main Python file)
# If your main file is named main.py, keep it as is
entrypoint = main.py

# (bool) Whether to copy library files
copy_mirrors = 1

[buildozer]

# (str) Android SDK version
android.sdk = 30

# (str) Android NDK version
android.ndk = 23b

# (bool) Clean build folder before build
clean_build = True