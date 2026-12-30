package prueba.anfitrion;

import android.app.Activity;
import android.appwidget.AppWidgetHost;
import android.appwidget.AppWidgetHostView;
import android.appwidget.AppWidgetManager;
import android.content.ComponentName;
import android.os.Bundle;
import android.util.Log;
import android.util.SizeF;
import android.view.Gravity;
import android.widget.FrameLayout;

import java.util.ArrayList;

public class Anfitrion extends Activity {
    private AppWidgetHost host;

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        int ancho = 179, alto = 193;
        float d = getResources().getDisplayMetrics().density;
        FrameLayout raiz = new FrameLayout(this);
        raiz.setBackgroundColor(0xFF20251F);
        setContentView(raiz);
        AppWidgetManager m = AppWidgetManager.getInstance(this);
        host = new AppWidgetHost(this, 7);
        int id = getPreferences(0).getInt("id", 0);
        if (id == 0 || m.getAppWidgetInfo(id) == null) {
            id = host.allocateAppWidgetId();
            Bundle o = new Bundle();
            o.putInt(AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH, ancho);
            o.putInt(AppWidgetManager.OPTION_APPWIDGET_MAX_WIDTH, ancho);
            o.putInt(AppWidgetManager.OPTION_APPWIDGET_MIN_HEIGHT, alto);
            o.putInt(AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT, alto);
            ArrayList<SizeF> t = new ArrayList<>();
            t.add(new SizeF(ancho, alto));
            o.putParcelableArrayList(AppWidgetManager.OPTION_APPWIDGET_SIZES, t);
            boolean ok = m.bindAppWidgetIdIfAllowed(id, new ComponentName("com.plantasbormujos.riego", "com.plantasbormujos.riego.widget.PlantaRiego"), o);
            Log.i("Anfitrion", "bind " + ok + " id " + id);
            if (!ok) return;
            getPreferences(0).edit().putInt("id", id).apply();
        }
        AppWidgetHostView v = host.createView(this, id, m.getAppWidgetInfo(id));
        v.setPadding(0, 0, 0, 0);
        raiz.addView(v, new FrameLayout.LayoutParams(Math.round(ancho * d), Math.round(alto * d), Gravity.CENTER));
    }

    @Override public boolean dispatchTouchEvent(android.view.MotionEvent e) {
        Log.i("ToqueDoble", "dedo " + e.getActionMasked() + " " + e.getEventTime());
        return super.dispatchTouchEvent(e);
    }

    // am start --ei ritmo 200: dos toques limpios en el centro del widget separados 200 ms
    @Override protected void onNewIntent(android.content.Intent i) {
        super.onNewIntent(i);
        int ritmo = i.getIntExtra("ritmo", 0);
        if (ritmo > 0) { toque(1000); toque(1000 + ritmo); }
    }

    private void toque(int dentro) {
        final android.view.View v = getWindow().getDecorView();
        final long[] t = new long[1];
        v.postDelayed(() -> { t[0] = android.os.SystemClock.uptimeMillis(); evento(v, t[0], 0); }, dentro);
        v.postDelayed(() -> evento(v, t[0], 1), dentro + 60);
    }

    private void evento(android.view.View v, long abajo, int accion) {
        android.view.MotionEvent e = android.view.MotionEvent.obtain(abajo, android.os.SystemClock.uptimeMillis(), accion, v.getWidth() / 2f, v.getHeight() / 2f, 0);
        dispatchTouchEvent(e);
        e.recycle();
    }

    @Override protected void onStart() { super.onStart(); host.startListening(); }
    @Override protected void onStop() { super.onStop(); host.stopListening(); }
}
