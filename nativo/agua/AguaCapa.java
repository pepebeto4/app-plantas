package com.reactnativeandroidwidget;

import android.content.Context;
import android.content.res.ColorStateList;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.widget.RemoteViews;

import com.facebook.react.bridge.ReadableMap;
import com.reactnativeandroidwidget.builder.ClickableView;

import java.util.List;

/**
 * Movimiento del widget. El fondo sigue siendo una imagen; encima van dibujos vectoriales animados dentro
 * de ProgressBar (agua, luces, hojas que caen) o capas de imagen que se mecen con layoutAnimation:
 * las dos formas que Android arranca solo en un widget.
 * Los datos llegan en clickActionData de la vista raíz: agua (diseño), aguaColores ("#RRGGBB,…")
 * y aguaCapas ("capa_000,,capa_001", una por hueco).
 */
final class AguaCapa {
    private AguaCapa() {}

    static void poner(Context context, RemoteViews widget, List<ClickableView> vistas, Uri imagen) {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.S || imagen == null) return;
        for (ClickableView vista : vistas) {
            ReadableMap datos = vista.getClickActionData();
            if (datos == null || !datos.hasKey("agua")) continue;
            String nombre = datos.getString("agua");
            int layout = disposicion(nombre);
            // Escenas: res/layout/mov_<nombre>.xml, generadas por herramientas/widget/mov.py
            if (layout == 0 && nombre != null) layout = context.getResources().getIdentifier("mov_" + nombre, "layout", context.getPackageName());
            if (layout == 0) return;
            RemoteViews capa = new RemoteViews(context.getPackageName(), layout);
            capa.setImageViewUri(R.id.agua_imagen, imagen);
            String lista = datos.hasKey("aguaColores") ? datos.getString("aguaColores") : "";
            String[] colores = lista == null || lista.isEmpty() ? new String[0] : lista.split(",");
            if (colores.length > 0) {
                tinte(capa, R.id.agua_a0, colores[0]);
                tinte(capa, R.id.agua_b0, colores[0]);
            }
            if (colores.length > 1) tinte(capa, R.id.agua_a1, colores[1]);
            if (colores.length > 2) tinte(capa, R.id.agua_a2, colores[2]);
            String capas = datos.hasKey("aguaCapas") ? datos.getString("aguaCapas") : null;
            if (capas != null && !capas.isEmpty()) {
                String[] nombres = capas.split(",", -1);
                int[] huecos = {R.id.capa_1, R.id.capa_2, R.id.capa_3};
                for (int i = 0; i < nombres.length && i < huecos.length; i++) {
                    if (nombres[i].isEmpty()) continue;
                    int dibujo = context.getResources().getIdentifier(nombres[i], "drawable", context.getPackageName());
                    if (dibujo != 0) capa.setImageViewResource(huecos[i], dibujo);
                }
            }
            widget.addView(R.id.rn_widget_clickable_container, capa);
            return;
        }
    }

    private static int disposicion(String nombre) {
        if (nombre == null) return 0;
        switch (nombre) {
            case "esq": return R.layout.agua_esq;
            case "esqs": return R.layout.agua_esqs;
            case "gota": return R.layout.agua_gota;
            case "ultima": return R.layout.agua_ultima;
            case "jardin": return R.layout.agua_jardin;
            case "contra": return R.layout.agua_contra;
            case "lamp": return R.layout.agua_lamp;
            case "planeta": return R.layout.agua_planeta;
            case "rever": return R.layout.agua_rever;
            case "lapida": return R.layout.agua_lapida;
            case "brota": return R.layout.agua_brota;
            case "encima": return R.layout.agua_encima;
            case "plantado": return R.layout.agua_plantado;
            case "columpio": return R.layout.agua_columpio;
            case "rendida": return R.layout.agua_rendida;
            case "sombra": return R.layout.agua_sombra;
            default: return 0;
        }
    }

    private static void tinte(RemoteViews capa, int id, String color) {
        capa.setColorStateList(id, "setIndeterminateTintList", ColorStateList.valueOf(Color.parseColor(color)));
    }
}
