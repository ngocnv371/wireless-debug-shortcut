@echo off
rem build.cmd            the debug APK: app\build\outputs\apk\debug\app-debug.apk
rem build.cmd release    the signed release, for Google Play:
rem                        app\build\outputs\bundle\release\app-release.aab
rem                        app\build\outputs\apk\release\app-release.apk
rem                      Signed with the upload key, which is named in the environment so that
rem                      no keystore or password is ever in the repo:
rem                        WIRELESS_DEBUG_KEYSTORE_ALIAS      the key's alias
rem                        WIRELESS_DEBUG_KEYSTORE_PASSWORD   the keystore's password
rem                        WIRELESS_DEBUG_KEYSTORE_PATH       the keystore file; when not set,
rem                                                           D:\keys\wireless-debug-android-upload-key.jks
rem Uses JAVA_HOME / ANDROID_HOME when set, else this machine's usual places.
setlocal
if not defined JAVA_HOME set "JAVA_HOME=D:\installed\jdk-23.0.2"
if not defined ANDROID_HOME set "ANDROID_HOME=%LOCALAPPDATA%\Android"
rem Gradle stops when the two name different folders.
set "ANDROID_SDK_ROOT="
set "TASKS=assembleDebug"
if /i "%~1"=="release" goto :release
if not "%~1"=="" (
    echo Unknown argument "%~1". Use: build.cmd [release]
    exit /b 1
)
goto :build

:release
if not defined WIRELESS_DEBUG_KEYSTORE_PATH set "WIRELESS_DEBUG_KEYSTORE_PATH=D:\keys\wireless-debug-android-upload-key.jks"
if not exist "%WIRELESS_DEBUG_KEYSTORE_PATH%" (
    echo Not built: no keystore at "%WIRELESS_DEBUG_KEYSTORE_PATH%".
    exit /b 1
)
if not defined WIRELESS_DEBUG_KEYSTORE_ALIAS goto :no_key
if not defined WIRELESS_DEBUG_KEYSTORE_PASSWORD goto :no_key
set "TASKS=assembleRelease bundleRelease"

:build
call "%~dp0gradlew.bat" --no-daemon -p "%~dp0." %TASKS%
exit /b %errorlevel%

:no_key
echo Not built: the upload key is not set. Set WIRELESS_DEBUG_KEYSTORE_ALIAS (its key alias) and
echo WIRELESS_DEBUG_KEYSTORE_PASSWORD (the keystore's password); see README.md.
exit /b 1
