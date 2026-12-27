package org.telegram.ui.Components.chat;

import android.graphics.RectF;
import android.view.Gravity;
import android.view.View;
import android.widget.FrameLayout;

public final class IosInputGlass {
    public static void position(View view, int edge, int inset) {
        if (view == null) return;
        if (!(view.getLayoutParams() instanceof FrameLayout.LayoutParams)) return;
        FrameLayout.LayoutParams p = (FrameLayout.LayoutParams) view.getLayoutParams();
        int gravity = Gravity.BOTTOM | edge;
        int left = edge == Gravity.LEFT ? inset : 0;
        int right = edge == Gravity.RIGHT ? inset : 0;
        if (p.gravity != gravity || p.leftMargin != left || p.rightMargin != right) {
            p.gravity = gravity;
            p.leftMargin = left;
            p.rightMargin = right;
            view.setLayoutParams(p);
        }
    }

    public static void actionBounds(RectF rect, int width, int height) {
        float radius = Math.min(width, height) * .5f;
        rect.set(width - 2 * radius, height - 2 * radius, width, height);
    }
}
