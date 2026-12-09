package vn.aitechx.wirelessdebug;

import android.app.Activity;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.os.Bundle;
import android.provider.Settings;
import android.util.Log;

/**
 * Opens Settings > Developer options > Wireless debugging and finishes at once. When Developer
 * options is turned off, Settings would only close itself again, so GuideActivity is shown instead.
 *
 * Android has no public intent action for that screen, so the routes below are tried in order and
 * the first one the system accepts wins. See README.md for what each one is.
 */
public final class ShortcutActivity extends Activity {
    private static final String TAG = "WirelessDebugShortcut";
    private static final String SETTINGS = "com.android.settings";
    // android.service.quicksettings.TileService.ACTION_QS_TILE_PREFERENCES
    private static final String QS_TILE_PREFERENCES = "android.service.quicksettings.action.QS_TILE_PREFERENCES";
    private static final String WIRELESS_TILE = "com.android.settings.development.qstile.DevelopmentTiles$WirelessDebugging";
    private static final String WIRELESS_FRAGMENT = "com.android.settings.development.WirelessDebuggingFragment";
    private static final String HIGHLIGHT_KEY = ":settings:fragment_args_key";
    // The row's preference key in Developer options.
    private static final String WIRELESS_ROW = "toggle_adb_wireless";

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        if (developerOptionsOn(this)) {
            open(this);
        } else {
            Log.i(TAG, "developer options is off: showing the guide");
            startActivity(new Intent(this, GuideActivity.class));
        }
        // Theme.NoDisplay requires finish() before onCreate returns.
        finish();
    }

    static boolean developerOptionsOn(Context context) {
        return Settings.Global.getInt(context.getContentResolver(),
                Settings.Global.DEVELOPMENT_SETTINGS_ENABLED, 0) != 0;
    }

    static void open(Context context) {
        Intent[] routes = {tileLongPress(true), tileLongPress(false), subSettings(),
                new Intent(Settings.ACTION_APPLICATION_DEVELOPMENT_SETTINGS), new Intent(Settings.ACTION_SETTINGS)};
        String[] names = {"tile long-press (explicit)", "tile long-press (package)", "SubSettings fragment",
                "developer options", "settings"};
        for (int i = 0; i < routes.length; i++) {
            routes[i].addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TASK);
            highlight(routes[i]);
            try {
                context.startActivity(routes[i]);
                Log.i(TAG, "opened by route: " + names[i]);
                return;
            } catch (RuntimeException e) {
                // ActivityNotFoundException: the ROM has no such activity. SecurityException: it is not exported.
                Log.i(TAG, "route failed: " + names[i] + " (" + e + ")");
            }
        }
    }

    /**
     * What System UI sends when the "Wireless debugging" quick-settings tile is long-pressed. Developer
     * options receives it (exported, no permission) and, on Android 11+, opens the wireless debugging
     * screen on top of itself when the tile named in the extra is that one.
     */
    private static Intent tileLongPress(boolean explicit) {
        Intent intent = new Intent(QS_TILE_PREFERENCES);
        if (explicit) {
            intent.setClassName(SETTINGS, "com.android.settings.Settings$DevelopmentSettingsDashboardActivity");
        } else {
            intent.setPackage(SETTINGS);
        }
        intent.putExtra(Intent.EXTRA_COMPONENT_NAME, new ComponentName(SETTINGS, WIRELESS_TILE));
        return intent;
    }

    /**
     * Asks a Settings page to scroll to the "Wireless debugging" row and flash it, for ROMs where a
     * route only reaches Developer options. Pages that don't know the extras ignore them.
     */
    private static void highlight(Intent intent) {
        Bundle args = new Bundle();
        args.putString(HIGHLIGHT_KEY, WIRELESS_ROW);
        intent.putExtra(HIGHLIGHT_KEY, WIRELESS_ROW);
        intent.putExtra(":settings:show_fragment_args", args);
    }

    /** The Settings sub-screen host with the fragment named directly. Not exported on AOSP; some ROMs differ. */
    private static Intent subSettings() {
        Intent intent = new Intent(Intent.ACTION_MAIN);
        intent.setClassName(SETTINGS, "com.android.settings.SubSettings");
        intent.putExtra(":settings:show_fragment", WIRELESS_FRAGMENT);
        return intent;
    }
}
