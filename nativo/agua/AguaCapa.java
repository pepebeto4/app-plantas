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
 * Agua en movimiento. El widget sigue siendo una imagen; encima van dibujos vectoriales animados
 * dentro de ProgressBar, que es lo único que Android arranca solo en un widget.
 * Los datos llegan en clickActionData de la vista raíz: agua (diseño) y aguaColores ("#RRGGBB,…").
 */
final class AguaCapa {
    private AguaCapa() {}

    static void poner(Context context, RemoteViews widget, List<ClickableView> vistas, Uri imagen) {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.S || imagen == null) return;
        for (ClickableView vista : vistas) {
            ReadableMap datos = vista.getClickActionData();
            if (datos == null || !datos.hasKey("agua")) continue;
            int layout = disposicion(datos.getString("agua"));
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
            default: return 0;
        }
    }

    private static void tinte(RemoteViews capa, int id, String color) {
        capa.setColorStateList(id, "setIndeterminateTintList", ColorStateList.valueOf(Color.parseColor(color)));
    }
}
