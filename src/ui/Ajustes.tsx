import { useState } from "react";
import { Pressable, ScrollView, StyleSheet, Text, TextInput, View } from "react-native";
import type { AjustesWidget } from "../data/widget";
import { useTema } from "./tema";

interface Props {
  ajustes: AjustesWidget | null;
  estado: string | null;
  onGuardar: (a: AjustesWidget | null) => void;
}

export function Ajustes({ ajustes, estado, onGuardar }: Props) {
  const t = useTema();
  const [gistId, setGistId] = useState(ajustes?.gistId ?? "");
  const [token, setToken] = useState(ajustes?.token ?? "");
  const listo = gistId.trim().length > 0 && token.trim().length > 0;

  const campo = [e.campo, { color: t.texto, backgroundColor: t.superficie, borderColor: t.linea }];

  return (
    <ScrollView style={{ flex: 1 }} contentContainerStyle={e.cont} keyboardShouldPersistTaps="handled">
      <Text style={[e.titulo, { color: t.texto }]}>Widget</Text>
      <Text style={[e.nota, { color: t.tenue }]}>
        La app publica la agenda de riegos en un Gist de GitHub y el widget la descarga de ahí. Cada vez que abres la
        app se actualiza.
      </Text>

      <Text style={[e.etiqueta, { color: t.tenue }]}>ID del Gist</Text>
      <TextInput
        style={campo}
        value={gistId}
        onChangeText={setGistId}
        autoCapitalize="none"
        autoCorrect={false}
        placeholder="a1b2c3..."
        placeholderTextColor={t.tenue}
      />

      <Text style={[e.etiqueta, { color: t.tenue }]}>Token de GitHub (permiso gist)</Text>
      <TextInput
        style={campo}
        value={token}
        onChangeText={setToken}
        autoCapitalize="none"
        autoCorrect={false}
        secureTextEntry
        placeholder="ghp_..."
        placeholderTextColor={t.tenue}
      />

      <Pressable
        disabled={!listo}
        onPress={() => onGuardar({ gistId: gistId.trim(), token: token.trim() })}
        style={[e.boton, { backgroundColor: t.acento, opacity: listo ? 1 : 0.4 }]}
      >
        <Text style={{ color: t.acentoTexto, fontWeight: "700", fontSize: 16 }}>Guardar y publicar</Text>
      </Pressable>

      {ajustes && (
        <Pressable
          onPress={() => {
            setGistId("");
            setToken("");
            onGuardar(null);
          }}
          style={e.quitar}
        >
          <Text style={{ color: t.atrasada, fontWeight: "600" }}>Desactivar</Text>
        </Pressable>
      )}

      {estado && <Text style={[e.estado, { color: t.texto }]}>{estado}</Text>}
    </ScrollView>
  );
}

const e = StyleSheet.create({
  cont: { padding: 20, gap: 8 },
  titulo: { fontSize: 28, fontWeight: "700", marginBottom: 4 },
  nota: { fontSize: 14, lineHeight: 20, marginBottom: 12 },
  etiqueta: { fontSize: 13, fontWeight: "600", marginTop: 8 },
  campo: { borderWidth: 1, borderRadius: 10, paddingHorizontal: 12, paddingVertical: 12, fontSize: 16 },
  boton: { marginTop: 16, borderRadius: 12, paddingVertical: 14, alignItems: "center" },
  quitar: { alignItems: "center", paddingVertical: 12 },
  estado: { marginTop: 8, fontSize: 15, textAlign: "center" },
});
