package org.telegram.ui.Components.blur3;

import android.content.SharedPreferences;
import android.os.Build;
import com.vgram.app.ui.GlassValues;
import org.telegram.messenger.MessagesController;
import org.telegram.utils.glass.GlassEngine;

public final class IosGlass {
    private static volatile GlassValues values;

    public static GlassValues current() {
        if (values == null) {
            SharedPreferences p = MessagesController.getGlobalMainSettings();
            values = new GlassValues(p.getInt("glass.angle", 0), p.getInt("glass.intensity", 75),
                    p.getInt("glass.tint", 100), p.getInt("glass.blur", 100), p.getInt("glass.tabs", 0),
                    p.getInt("glass.glare", 1), p.getInt("glass.menu", 100), p.getBoolean("glass.menu.enabled", true)).normalized();
        }
        return values;
    }

    public static boolean motionAllowed() {
        return org.telegram.messenger.SharedConfig.animationsEnabled() &&
                (Build.VERSION.SDK_INT < 26 || android.animation.ValueAnimator.areAnimatorsEnabled());
    }

    public static void update(GlassValues next) {
        GlassValues v = next.normalized();
        if (v.equals(current())) return;
        values = v;
        MessagesController.getGlobalMainSettings().edit()
                .putInt("glass.angle", v.getAngle()).putInt("glass.intensity", v.getIntensity())
                .putInt("glass.tint", v.getTint()).putInt("glass.blur", v.getBlur())
                .putInt("glass.tabs", v.getTabTransparency()).putInt("glass.glare", v.getGlare())
                .putInt("glass.menu", v.getMenuBlur()).putBoolean("glass.menu.enabled", v.getMenuBlurEnabled()).apply();
        GlassEngine.invalidateGlassEffects();
    }

    public static void reset() { update(new GlassValues()); }
}
