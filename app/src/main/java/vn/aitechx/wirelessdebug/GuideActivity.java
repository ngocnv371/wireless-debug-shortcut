package vn.aitechx.wirelessdebug;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.provider.Settings;

/**
 * Shown when Developer options is turned off: says why nothing opened and how to turn it on. Once
 * it is on (checked each time this screen comes back), it carries on to Wireless debugging.
 */
public final class GuideActivity extends Activity {
    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        setContentView(R.layout.guide);
        findViewById(R.id.open_about).setOnClickListener(view -> openAboutPhone());
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (ShortcutActivity.developerOptionsOn(this)) {
            ShortcutActivity.open(this);
            finish();
        }
    }

    /** Opened in this task, so Back from Settings returns here and onResume checks again. */
    private void openAboutPhone() {
        try {
            startActivity(new Intent(Settings.ACTION_DEVICE_INFO_SETTINGS));
        } catch (RuntimeException e) {
            startActivity(new Intent(Settings.ACTION_SETTINGS));
        }
    }
}
