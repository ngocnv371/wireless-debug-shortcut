# Google Play listing (draft)

Text for the Play Console's main store listing, in English (en-US). Limits: app name 30
characters, short description 80, full description 4000.

## App name

```
Wireless Debug Shortcut
```

## Short description

```
One tap from your home screen to the Wireless debugging settings screen.
```

## Full description

```
Wireless Debug Shortcut is a home-screen icon that opens Settings > Developer options > Wireless debugging for you.

If you pair your phone with adb over Wi-Fi, you know the routine: the port changes every time wireless debugging is switched on, so you go back through Settings, System, Developer options, and scroll to Wireless debugging to read it again. This app replaces that trip with one tap.

WHAT IT DOES
• Tap the icon and the Wireless debugging screen opens, with the IP address, port and pairing options.
• The app closes itself straight away. It has no screen of its own to get in the way.
• If Developer options is turned off, it shows a short guide to turning it on, with a button that takes you to About phone. Once Developer options is on, it carries on to Wireless debugging by itself.

WHAT IT DOES NOT DO
• No permissions. It only asks the Settings app to show a screen.
• No network access, no ads, no analytics, no accounts.
• It does not switch wireless debugging on or off, pair devices, or read your port. You stay in control in Settings.

GOOD TO KNOW
• Wireless debugging exists on Android 11 and newer. On older versions the app opens Developer options instead.
• Android has no official link to the Wireless debugging screen, so the app uses the same route as long-pressing the Wireless debugging quick-settings tile. On phones with stock-style Settings this opens the screen directly.
• Some manufacturers change the Settings app. On those phones (ColorOS, for example) the app opens Developer options scrolled to the Wireless debugging row, so it is one more tap.
• Developer options is meant for developers. Leave wireless debugging off when you are not using it.

Small, free and open source.
```

## What's new (first release)

```
First release.
```

## Categorisation

- **App or game:** App
- **Category:** Tools
- **Tags:** Developer tools (if offered), Utilities
- **Price:** Free
- **Contains ads:** No
- **In-app purchases:** No

## Store listing contact details

- **Email:** aitechxvn@gmail.com (shown publicly)
- **Website:** https://ngocnv371.github.io/wireless-debug-shortcut/
- **Privacy policy URL:** https://ngocnv371.github.io/wireless-debug-shortcut/privacy.html

Both pages are the `site/` folder of this repository, published by the Pages workflow
(`.github/workflows/pages.yml`). They are live only after that workflow has run once.

## Graphics

All in this folder; see the README's "Store images" section.

- **App icon:** `icon-512.png`
- **Feature graphic:** `feature-graphic-1024x500.png`
- **Phone screenshots:** `screenshots/phone-1` to `phone-5`
- **Tablet screenshots:** none made. Play asks for them only to feature the app on tablets.

## App content answers

What the console's "App content" section will ask, and the answer that matches the app as built.

| Question | Answer |
|---|---|
| Privacy policy | The URL above |
| Ads | No ads |
| App access | All functionality is available without special access |
| Content rating questionnaire | Category "Utility, productivity, communication or other"; no to every content question |
| Target audience | 13-15, 16-17 and 18 and over. This is who the listing is aimed at, not who may install it. Ticking a group under 13 puts the app under Play's Families policy, with extra requirements, and is not needed for younger users to find or use it |
| News app | No |
| Data safety: does the app collect or share user data? | No |
| Government app | No |
| Financial features | None |
| Health | None |

## Notes

- **The "one tap" claim.** The listing says one tap, and explains under "Good to know" that some
  phones need a second. Checked on two devices only: direct on MuMu (Android 15), one tap short on
  an OPPO CPH1907 (ColorOS, Android 11).
- **"Open source."** The repository is public but has no licence file, so nobody else has the
  right to reuse the code yet. Add one (MIT or Apache-2.0 are the usual picks) to make the claim
  complete.
