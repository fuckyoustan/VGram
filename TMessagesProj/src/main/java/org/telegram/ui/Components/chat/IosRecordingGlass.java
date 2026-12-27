package org.telegram.ui.Components.chat;

import android.graphics.Canvas;
import android.graphics.Paint;
import org.telegram.ui.Components.blur3.IosGlass;
import static org.telegram.messenger.AndroidUtilities.dp;

public final class IosRecordingGlass {
    private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private float level;

    public void setLevel(float amplitude) {
        level = IosGlass.motionAllowed() ? Math.min(1, Math.max(0, amplitude)) : 0;
    }

    public void drawPulse(Canvas canvas, float x, float y, float scale, int color) {
        paint.setColor(color);
        paint.setAlpha(42 + Math.round(50 * level));
        canvas.drawCircle(x, y, dp(44 + 14 * level) * scale, paint);
    }
}
