package com.reactnativeandroidwidget;

import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.util.Log;

/**
 * Los widgets solo reciben toques sueltos. El primero espera ESPERA ms antes de abrir la app;
 * si en ese rato llega otro, no se abre y se cambia de diseño.
 * No se usa goAsync(): Android no entrega el segundo toque hasta que acaba el primero.
 */
final class ToqueDoble {
    private static final long ESPERA = 500;
    private static final long CALMA = 900; // tras un cambio, un toque de más no abre la app
    private static final Handler reloj = new Handler(Looper.getMainLooper());
    private static Runnable pendiente;
    private static long ultimoCambio = -CALMA;

    private ToqueDoble() {}

    static void recibir(Runnable abrir, Runnable cambiar) {
        Log.i("ToqueDoble", "recibido " + SystemClock.uptimeMillis() + (pendiente != null ? " doble" : ""));
        if (pendiente != null) {
            reloj.removeCallbacks(pendiente);
            pendiente = null;
            ultimoCambio = SystemClock.uptimeMillis();
            cambiar.run();
            return;
        }
        final boolean seguido = SystemClock.uptimeMillis() - ultimoCambio < CALMA;
        pendiente = () -> {
            pendiente = null;
            if (!seguido) abrir.run();
        };
        reloj.postDelayed(pendiente, ESPERA);
    }
}
