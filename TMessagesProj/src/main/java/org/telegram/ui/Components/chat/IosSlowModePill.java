package org.telegram.ui.Components.chat;

import android.graphics.Canvas;
import android.graphics.Paint;
import static org.telegram.messenger.AndroidUtilities.dp;

public final class IosSlowModePill {
    private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);

    public void draw(Canvas canvas, int width, int height, int color) {
        paint.setColor(color);
        paint.setAlpha(26);
        int y = height / 2, r = dp(17);
        canvas.drawRoundRect(dp(2), y - r, width - dp(2), y + r, r, r, paint);
    }
}
