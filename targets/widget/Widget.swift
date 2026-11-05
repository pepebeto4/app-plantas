import SwiftUI
import WidgetKit

// MARK: - Datos

struct PlantaAgenda: Codable {
    let id: String
    let nombre: String
    let proximo: String?
    let estado: String
}

struct Agenda: Codable {
    let generado: String
    let plantas: [PlantaAgenda]
}

struct EntradaRiego: TimelineEntry {
    let date: Date
    let agenda: Agenda?
    let mensaje: String?
}

func diasHasta(_ iso: String?, desde hoy: Date) -> Int? {
    guard let iso else { return nil }
    let f = DateFormatter()
    f.locale = Locale(identifier: "en_US_POSIX")
    f.dateFormat = "yyyy-MM-dd"
    guard let fecha = f.date(from: iso) else { return nil }
    let cal = Calendar.current
    return cal.dateComponents([.day], from: cal.startOfDay(for: hoy), to: cal.startOfDay(for: fecha)).day
}

func textoDias(_ dias: Int?) -> String {
    guard let d = dias else { return "Sin registrar" }
    if d < 0 { return d == -1 ? "Atrasada 1 día" : "Atrasada \(-d) días" }
    if d == 0 { return "Hoy" }
    if d == 1 { return "Mañana" }
    return "En \(d) días"
}

func colorDias(_ dias: Int?) -> Color {
    guard let d = dias else { return .gray }
    if d < 0 { return Color(red: 0.84, green: 0.33, blue: 0.22) }
    if d == 0 { return Color(red: 0.85, green: 0.58, blue: 0.10) }
    return Color(red: 0.27, green: 0.60, blue: 0.40)
}

// MARK: - Proveedor

struct Proveedor: TimelineProvider {
    func placeholder(in context: Context) -> EntradaRiego {
        EntradaRiego(
            date: Date(),
            agenda: Agenda(generado: "", plantas: [
                PlantaAgenda(id: "a", nombre: "Monstera", proximo: nil, estado: "ok"),
            ]),
            mensaje: nil
        )
    }

    func getSnapshot(in context: Context, completion: @escaping (EntradaRiego) -> Void) {
        descargar { completion($0) }
    }

    func getTimeline(in context: Context, completion: @escaping (Timeline<EntradaRiego>) -> Void) {
        descargar { entrada in
            let cal = Calendar.current
            let medianoche = cal.date(byAdding: .minute, value: 1, to: cal.startOfDay(for: cal.date(byAdding: .day, value: 1, to: Date())!))!
            // Una entrada ahora y otra tras medianoche: los "días restantes" se recalculan solos.
            let entradas = [
                entrada,
                EntradaRiego(date: medianoche, agenda: entrada.agenda, mensaje: entrada.mensaje),
            ]
            let siguiente = cal.date(byAdding: .hour, value: 3, to: Date())!
            completion(Timeline(entries: entradas, policy: .after(siguiente)))
        }
    }

    private func descargar(_ fin: @escaping (EntradaRiego) -> Void) {
        let ahora = Date()
        guard agendaURL.hasPrefix("http"), var comps = URLComponents(string: agendaURL) else {
            fin(EntradaRiego(date: ahora, agenda: nil, mensaje: "Falta configurar la URL"))
            return
        }
        // Parámetro para saltar la caché de GitHub
        comps.queryItems = [URLQueryItem(name: "t", value: String(Int(ahora.timeIntervalSince1970)))]
        guard let url = comps.url else {
            fin(EntradaRiego(date: ahora, agenda: nil, mensaje: "URL no válida"))
            return
        }
        var peticion = URLRequest(url: url)
        peticion.cachePolicy = .reloadIgnoringLocalCacheData
        peticion.timeoutInterval = 15
        URLSession.shared.dataTask(with: peticion) { datos, _, _ in
            if let datos, let agenda = try? JSONDecoder().decode(Agenda.self, from: datos) {
                fin(EntradaRiego(date: ahora, agenda: agenda, mensaje: nil))
            } else {
                fin(EntradaRiego(date: ahora, agenda: nil, mensaje: "Abre la app para publicar la agenda"))
            }
        }.resume()
    }
}

// MARK: - Vistas

struct VistaRiego: View {
    @Environment(\.widgetFamily) var familia
    let entrada: EntradaRiego

    private var ordenadas: [(PlantaAgenda, Int?)] {
        (entrada.agenda?.plantas ?? [])
            .map { ($0, diasHasta($0.proximo, desde: entrada.date)) }
            .sorted { ($0.1 ?? Int.max) < ($1.1 ?? Int.max) }
    }

    var body: some View {
        Group {
            if let mensaje = entrada.mensaje {
                Text(mensaje).font(.footnote).foregroundStyle(.secondary).multilineTextAlignment(.center)
            } else if familia == .systemSmall {
                pequeno
            } else {
                mediano
            }
        }
        .containerBackground(for: .widget) { Color(.systemBackground) }
    }

    private var pequeno: some View {
        let lista = ordenadas
        let pendientes = lista.filter { ($0.1 ?? 1) <= 0 }.count
        return VStack(alignment: .leading, spacing: 4) {
            Text("PRÓXIMO RIEGO").font(.system(size: 10, weight: .bold)).foregroundStyle(.secondary)
            if let primera = lista.first {
                Text(primera.0.nombre).font(.headline).lineLimit(2)
                Text(textoDias(primera.1)).font(.title3.bold()).foregroundStyle(colorDias(primera.1))
            }
            Spacer(minLength: 0)
            Text(pendientes == 0 ? "Nada pendiente hoy" : "\(pendientes) por regar")
                .font(.caption).foregroundStyle(.secondary)
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .leading)
    }

    private var mediano: some View {
        let lista = Array(ordenadas.prefix(familia == .systemMedium ? 3 : 6))
        return VStack(alignment: .leading, spacing: 6) {
            Text("RIEGOS").font(.system(size: 10, weight: .bold)).foregroundStyle(.secondary)
            ForEach(lista, id: \.0.id) { item in
                HStack {
                    Circle().fill(colorDias(item.1)).frame(width: 8, height: 8)
                    Text(item.0.nombre).font(.subheadline).lineLimit(1)
                    Spacer()
                    Text(textoDias(item.1)).font(.subheadline.bold()).foregroundStyle(colorDias(item.1))
                }
            }
            Spacer(minLength: 0)
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .leading)
    }
}

// MARK: - Widget

struct WidgetRiego: Widget {
    let kind = "WidgetRiego"

    var body: some WidgetConfiguration {
        StaticConfiguration(kind: kind, provider: Proveedor()) { entrada in
            VistaRiego(entrada: entrada)
        }
        .configurationDisplayName("Riegos")
        .description("Qué planta toca regar y cuándo.")
        .supportedFamilies([.systemSmall, .systemMedium])
    }
}

@main
struct PaqueteWidgets: WidgetBundle {
    var body: some Widget {
        WidgetRiego()
    }
}
