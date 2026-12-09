@echo off
rem Builds the debug APK: app\build\outputs\apk\debug\app-debug.apk
rem Uses JAVA_HOME / ANDROID_HOME when set, else this machine's usual places.
setlocal
if not defined JAVA_HOME set "JAVA_HOME=D:\installed\jdk-23.0.2"
if not defined ANDROID_HOME set "ANDROID_HOME=%LOCALAPPDATA%\Android"
rem Gradle stops when the two name different folders.
set "ANDROID_SDK_ROOT="
call "%~dp0gradlew.bat" --no-daemon -p "%~dp0." assembleDebug
exit /b %errorlevel%
