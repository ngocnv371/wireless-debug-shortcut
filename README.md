# Wireless debug shortcut

A launcher icon that opens **Settings > Developer options > Wireless debugging** in one tap, to
read the current pairing/connect port. It asks for no permissions and normally shows nothing of
its own: `ShortcutActivity` starts Settings and finishes.

When Developer options is turned off (`Settings.Global.DEVELOPMENT_SETTINGS_ENABLED` is 0 or
unset), Settings would only close itself again, so the app shows a guide screen instead
(`GuideActivity`): how to turn Developer options on, with a button to About phone. Coming back to
that screen with Developer options on carries straight on to Wireless debugging.

## Build

```
build.cmd
```

This writes `app\build\outputs\apk\debug\app-debug.apk` (debug-signed, about 11 KB). It runs
`gradlew --no-daemon assembleDebug` with `JAVA_HOME` and `ANDROID_HOME` from the environment, or
`D:\installed\jdk-23.0.2` and `%LOCALAPPDATA%\Android` when they are not set. Needs SDK platform
36; AGP 8.6.1, Gradle 8.11.1.

### Release build (Google Play)

```
build.cmd release
```

This writes `app\build\outputs\bundle\release\app-release.aab` (what Play takes) and
`app\build\outputs\apk\release\app-release.apk`, both signed with the upload key. The key is named
in the environment, so neither the keystore nor its password is ever in the repo:

| Variable | Value |
|---|---|
| `WIRELESS_DEBUG_KEYSTORE_ALIAS` | The key's alias |
| `WIRELESS_DEBUG_KEYSTORE_PASSWORD` | The keystore's password |
| `WIRELESS_DEBUG_KEYSTORE_PATH` | The keystore file; when not set, `D:\keys\wireless-debug-android-upload-key.jks` |

Keep a backup of the keystore and its password: Play accepts updates only from this key.

## Install

With the phone connected over adb (`<port>` is the one the Wireless debugging screen shows):

```
adb connect 192.168.1.2:<port>
adb install -r app\build\outputs\apk\debug\app-debug.apk
```

Or copy the APK to the phone and open it there. The icon is named "Wireless debug".

## How it gets to the screen

Android has no public intent action for the Wireless debugging screen, so
`ShortcutActivity` tries these in order and stops at the first one the system accepts:

1. **Quick-settings tile long-press.** The intent System UI sends when the "Wireless debugging"
   tile is long-pressed: action `android.service.quicksettings.action.QS_TILE_PREFERENCES` to
   `com.android.settings/.Settings$DevelopmentSettingsDashboardActivity`, with
   `Intent.EXTRA_COMPONENT_NAME` naming
   `com.android.settings/.development.qstile.DevelopmentTiles$WirelessDebugging`. That activity is
   exported with no permission, and on AOSP Android 11+ Developer options then opens the Wireless
   debugging screen on top of itself. Tried first with the explicit activity, then with only the
   Settings package.
2. **SubSettings with the fragment named**: `com.android.settings/.SubSettings` with
   `:settings:show_fragment` = `com.android.settings.development.WirelessDebuggingFragment`. Not
   exported on AOSP (throws `SecurityException`), kept for ROMs that do export it.
3. `Settings.ACTION_APPLICATION_DEVELOPMENT_SETTINGS` (Developer options).
4. `Settings.ACTION_SETTINGS`.

Every route also carries the Settings "scroll to this row" extras (`:settings:fragment_args_key` =
`toggle_adb_wireless`, plain and inside `:settings:show_fragment_args`), so a ROM that only
reaches Developer options still opens it scrolled to the Wireless debugging row.

A route counts as accepted when `startActivity` does not throw, so on a ROM whose Developer
options ignores the tile extra, route 1 lands on Developer options rather than moving on to
route 2.

## On the OPPO CPH1907 (Android 11, ColorOS) — checked 2026-12-09

- There is no direct route. ColorOS removed the "Wireless debugging" quick-settings tile and its
  own Developer options page ignores the tile extra; `SubSettings` is not exported.
- Route 1 is the one that runs. It opens Developer options scrolled to the **Wireless debugging**
  row, so it is icon tap, then one tap on the row.

## On MuMu Player (Android 15, AOSP-style Settings) — checked 2026-12-09

- Goes **straight to the Wireless debugging screen**, by route 1 with only the Settings package
  named. The explicit activity name does not exist there (Developer options is
  `Settings$DevelopmentSettingsActivity` on this image), which is why both forms are tried.
- With Developer options turned off, the route is accepted but Settings closes itself at once and
  nothing appears, which is why the guide screen exists. Checked there too: guide shown, About
  phone opens, and Back after turning Developer options on lands on Wireless debugging.

## Reading the port without the phone

While wireless debugging is on and the PC is on the same Wi-Fi, adb can find the port itself:

```
adb mdns services
```

prints a line like `adb-…  _adb-tls-connect._tcp  192.168.1.2:41241`, which is the address for
`adb connect`. Checked with platform-tools 37.0.1 against the same phone.

Which route was used is logged:

```
adb logcat -s WirelessDebugShortcut
```

## Store images

`store/` holds the listing images, sized for Google Play:

- `icon-512.png`: the 512x512 icon (full square; the store rounds it).
- `feature-graphic-1024x500.png`, and `social-1200x630.png` for link previews.
- `screenshots/phone-1..5-*.png`: five 1080x1920 phone screenshots with captions.
- `raw/`: the plain 1080x1920 captures the screenshots are built from (MuMu, Android 15).

`python store/make.py` draws them again with headless Edge after a caption or capture changes.
`store/listing.md` is the listing text and the answers for the Play Console's forms.

## Web pages

`site/` is a small home page and the privacy policy. The Pages workflow
(`.github/workflows/pages.yml`) publishes it on every push to `master` that touches it:

- https://ngocnv371.github.io/wireless-debug-shortcut/
- https://ngocnv371.github.io/wireless-debug-shortcut/privacy.html

One-time setup on GitHub: **Settings > Pages > Source: GitHub Actions**.

## Status

Built, installed and checked on the OPPO CPH1907 and on MuMu Player (Android 15); both behave as
described above. No stock Android 11-14 device has been tried.
