package org.telegram.ui.Components.chat;

import android.graphics.Rect;
import android.view.MotionEvent;
import android.view.View;
import androidx.annotation.NonNull;
import com.vgram.app.ui.MenuGesture;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.Set;

/** Routes swipe-release gestures across Telegram's native message action rows. */
public final class IosMessageMenu implements View.OnTouchListener {
    private final ArrayList<View> targets = new ArrayList<>();
    private final ArrayList<Integer> optionIds = new ArrayList<>();
    private final Set<Integer> allowed = new HashSet<>();
    private final View focusRestoreView;
    private final Rect bounds = new Rect();
    private final int[] rootLocation = new int[2];
    private Integer armed;
    private boolean dismissed;

    public IosMessageMenu(@NonNull View focusRestoreView) {
        this.focusRestoreView = focusRestoreView;
    }

    public void bind(@NonNull View target, int optionId) {
        if (!target.isClickable()) return;
        targets.add(target);
        optionIds.add(optionId);
        allowed.add(optionId);
        target.setOnTouchListener(this);
    }

    @Override
    public boolean onTouch(View source, MotionEvent event) {
        int action = event.getActionMasked();
        if (dismissed) return false;
        if (action == MotionEvent.ACTION_CANCEL || action == MotionEvent.ACTION_POINTER_DOWN) {
            cancelGesture(true);
            return true;
        }
        if (action == MotionEvent.ACTION_DOWN || (action == MotionEvent.ACTION_MOVE && tracking)) {
            tracking = true;
            arm(hit(event.getRawX(), event.getRawY()));
            return true;
        }
        if (action == MotionEvent.ACTION_UP) {
            Integer target = hit(event.getRawX(), event.getRawY());
            Integer option = MenuGesture.release(armed, target, allowed, false);
            tracking = false;
            arm(null);
            if (option != null) {
                View targetView = find(option, event.getRawX(), event.getRawY());
                if (targetView != null && targetView.isEnabled() && targetView.isShown()) {
                    targetView.performClick();
                    return true;
                }
            }
            return true;
        }
        return true;
    }

    private boolean tracking;

    private void arm(Integer option) {
        armed = option;
        for (int i = 0; i < targets.size(); i++) {
            targets.get(i).setPressed(optionIds.get(i).equals(option));
        }
    }

    private Integer hit(float rawX, float rawY) {
        for (int i = targets.size() - 1; i >= 0; i--) {
            View target = targets.get(i);
            if (!target.isShown() || !target.isEnabled() || !target.getGlobalVisibleRect(bounds)) continue;
            target.getRootView().getLocationOnScreen(rootLocation);
            if (bounds.contains((int) rawX - rootLocation[0], (int) rawY - rootLocation[1])) return optionIds.get(i);
        }
        return null;
    }

    private View find(int optionId, float rawX, float rawY) {
        for (int i = targets.size() - 1; i >= 0; i--) {
            View target = targets.get(i);
            target.getRootView().getLocationOnScreen(rootLocation);
            if (optionIds.get(i) == optionId && target.isShown() && target.getGlobalVisibleRect(bounds)
                    && bounds.contains((int) rawX - rootLocation[0], (int) rawY - rootLocation[1])) return target;
        }
        return null;
    }

    public void dismiss() {
        if (dismissed) return;
        dismissed = true;
        cancelGesture(true);
        for (View target : targets) target.setOnTouchListener(null);
        if (focusRestoreView.isShown() && focusRestoreView.isAttachedToWindow()) {
            focusRestoreView.requestFocus();
            focusRestoreView.sendAccessibilityEvent(android.view.accessibility.AccessibilityEvent.TYPE_VIEW_FOCUSED);
        }
        targets.clear();
        optionIds.clear();
        allowed.clear();
    }

    public void cancelGesture(boolean cancelled) {
        if (cancelled) {
            MenuGesture.release(armed, null, allowed, true);
            tracking = false;
            arm(null);
        }
    }
}
