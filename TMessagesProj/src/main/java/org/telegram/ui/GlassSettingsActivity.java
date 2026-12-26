package org.telegram.ui;

import static org.telegram.messenger.AndroidUtilities.dp;
import static org.telegram.messenger.LocaleController.getString;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.SeekBar;
import android.widget.Switch;
import android.widget.TextView;
import com.vgram.app.ui.GlassValues;
import org.telegram.messenger.R;
import org.telegram.ui.ActionBar.ActionBar;
import org.telegram.ui.ActionBar.BaseFragment;
import org.telegram.ui.ActionBar.Theme;
import org.telegram.ui.Components.blur3.IosGlass;

public class GlassSettingsActivity extends BaseFragment {
    private final int[] names = {R.string.VgramGlassAngle, R.string.VgramGlassIntensity, R.string.VgramGlassTint,
            R.string.VgramGlassBlur, R.string.VgramGlassTransparency, R.string.VgramGlassGlare, R.string.VgramGlassMenuBlur};
    private final int[] min = {0,0,0,10,0,0,20}, max = {360,150,100,200,75,2,150};
    private final SeekBar[] bars = new SeekBar[names.length];
    private Switch menu;
    private View preview;

    @Override public View createView(Context context) {
        actionBar.setBackButtonImage(R.drawable.ic_ab_back);
        actionBar.setTitle(getString(R.string.VgramGlass));
        actionBar.setActionBarMenuOnItemClick(new ActionBar.ActionBarMenuOnItemClick() {
            @Override public void onItemClick(int id) { if (id == -1) finishFragment(); }
        });
        LinearLayout root = new LinearLayout(context);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackgroundColor(getThemedColor(Theme.key_windowBackgroundWhite));
        preview = new View(context) {
            final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
            @Override protected void onDraw(Canvas canvas) {
                GlassValues v = IosGlass.current();
                int cx = getWidth()/2, cy = getHeight()/2;
                int accent = getThemedColor(Theme.key_windowBackgroundWhiteBlueText);
                paint.setStyle(Paint.Style.FILL);
                paint.setColor(accent);
                float blur = v.getBlur() / 100f;
                paint.setMaskFilter(new android.graphics.BlurMaskFilter(dp(4) * blur, android.graphics.BlurMaskFilter.Blur.NORMAL));
                canvas.drawCircle(cx - dp(44), cy, dp(26), paint);
                if (v.getMenuBlurEnabled()) paint.setMaskFilter(new android.graphics.BlurMaskFilter(dp(10) * v.getMenuBlur()/100f, android.graphics.BlurMaskFilter.Blur.NORMAL));
                else paint.setMaskFilter(null);
                canvas.drawCircle(cx + dp(44), cy, dp(18), paint);
                paint.setMaskFilter(null);
                paint.setColor(Theme.multAlpha(getThemedColor(Theme.key_windowBackgroundGray), (.3f + v.getTint() * .005f) * (1f - v.getTabTransparency()/100f)));
                canvas.drawRoundRect(cx-dp(84),cy-dp(24),cx+dp(84),cy+dp(24),dp(24),dp(24),paint);
                canvas.rotate(v.getAngle(),cx,cy);
                paint.setColor(accent);
                paint.setStyle(Paint.Style.STROKE);
                paint.setStrokeWidth(dp(1) + dp(3)*v.getIntensity()/150f);
                canvas.drawArc(cx-dp(16),cy-dp(16),cx+dp(16),cy+dp(16),-60,120,false,paint);
                if (v.getGlare() != 0) {
                    paint.setColor(getThemedColor(Theme.key_windowBackgroundWhiteBlackText));
                    paint.setStrokeWidth(dp(1));
                    canvas.drawArc(cx-dp(21),cy-dp(21),cx+dp(21),cy+dp(21),210,v.getGlare()==2 ? 360 : 70,false,paint);
                }
            }
        };
        preview.setLayerType(View.LAYER_TYPE_SOFTWARE, null);
        root.addView(preview, -1, dp(80));
        ScrollView scroll = new ScrollView(context);
        root.addView(scroll, -1, -1);
        LinearLayout list = new LinearLayout(context);
        list.setPadding(dp(18),dp(8),dp(18),dp(32));
        list.setOrientation(LinearLayout.VERTICAL);
        scroll.addView(list);
        menu = new Switch(context);
        menu.setText(getString(R.string.VgramGlassMenuBlur));
        menu.setMinHeight(dp(48));
        menu.setTextColor(getThemedColor(Theme.key_windowBackgroundWhiteBlackText));
        for (int i=0;i<names.length;i++) {
            final int index = i, step = i == 6 ? 5 : 1;
            if (i == 6) list.addView(menu, -1, -2);
            TextView label = new TextView(context);
            label.setTextColor(getThemedColor(Theme.key_windowBackgroundWhiteBlackText));
            label.setTextSize(16);
            label.setGravity(Gravity.START);
            list.addView(label);
            SeekBar bar = bars[i] = new SeekBar(context);
            bar.setMax((max[i] - min[i])/step);
            list.addView(bar, -1, dp(48));
            bar.setOnSeekBarChangeListener(new SeekBar.OnSeekBarChangeListener() {
                public void onStartTrackingTouch(SeekBar view) {}
                public void onStopTrackingTouch(SeekBar view) {}
                public void onProgressChanged(SeekBar view, int progress, boolean user) {
                    int value = min[index] + progress*step;
                    String text = index == 5 ? getString(R.string.VgramGlassModes).split("\\|")[value] : value + (index == 0 ? "°" : "%");
                    label.setText(getString(names[index]) + ": " + text);
                    view.setContentDescription(label.getText());
                    if (user) update();
                }
            });
            bar.setProgress(1);
            bar.setProgress(0);
        }
        menu.setOnCheckedChangeListener((v,enabled) -> { bars[6].setEnabled(enabled); update(); });
        Button reset = new Button(context);
        reset.setText(getString(R.string.VgramGlassReset));
        reset.setOnClickListener(v -> { IosGlass.reset(); bind(); });
        list.addView(reset,-1,-2);
        bind();
        return fragmentView = root;
    }

    private void bind() {
        GlassValues v = IosGlass.current();
        int[] values = {v.getAngle(), v.getIntensity(), v.getTint(), v.getBlur(), v.getTabTransparency(), v.getGlare(), v.getMenuBlur()};
        for (int i=0;i<bars.length;i++) bars[i].setProgress((values[i]-min[i])/(i==6 ? 5 : 1));
        menu.setChecked(v.getMenuBlurEnabled());
        bars[6].setEnabled(menu.isChecked());
        preview.invalidate();
    }

    private void update() {
        IosGlass.update(new GlassValues(bars[0].getProgress(), bars[1].getProgress(), bars[2].getProgress(),
                10 + bars[3].getProgress(), bars[4].getProgress(), bars[5].getProgress(), 20 + 5*bars[6].getProgress(), menu.isChecked()));
        preview.invalidate();
    }
}
