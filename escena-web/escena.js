// Cuarto 3D a color. Se ejecuta dentro de la vista web de la app (el generador lo incrusta como texto).
// Mensajes de la app -> escena: window.recibir({ momento, pared, seleccion, centro, centroPlanta, sed: { id: 0-1 }, lluvia, parado })
// Mensajes escena -> app: { tipo: "listo" } | { tipo: "tocar", id }
window.crearCuarto = function (canvas, op) {
  "use strict";
  op = op || {};
  var T3 = THREE, W = 3.1, D = 2.9, H = 2.6, T = 0.09;
  var V = { x0: 1.05, x1: 2.15, y0: 0.95, y1: 2.15 };
  var renderer = new T3.WebGLRenderer({ canvas: canvas, antialias: true, alpha: true, preserveDrawingBuffer: !!op.foto });
  renderer.setPixelRatio(op.foto ? 1 : Math.min(window.devicePixelRatio || 1, 2));
  renderer.outputEncoding = T3.sRGBEncoding;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = T3.PCFSoftShadowMap;
  renderer.shadowMap.autoUpdate = false; // las sombras solo se recalculan cuando cambia la luz o aparece una pared
  var sucio = true;
  var scene = new T3.Scene();
  var camera = new T3.OrthographicCamera(-1, 1, 1, -1, 0.1, 50);
  var col = function (c) { return new T3.Color(c).convertSRGBToLinear(); };
  var lam = function (c, e) { var m = new T3.MeshPhongMaterial({ color: col(c), specular: 0x000000, shininess: 1 }); if (e) { m.emissive = col(e); } return m; };

  var hemi = new T3.HemisphereLight(0xffffff, 0xffffff, 1);
  var sun = new T3.DirectionalLight(0xffffff, 1);
  sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.012; sun.shadow.radius = 3;
  Object.assign(sun.shadow.camera, { left: -3.2, right: 3.2, top: 3.2, bottom: -3.2, near: 0.5, far: 14 });
  var relleno = new T3.DirectionalLight(0xffffff, 0.4);
  var lampara = new T3.PointLight(0xff7a2e, 0, 3.4, 1.6); lampara.position.set(0.32, 1.05, 1.12);
  var pantalla = new T3.PointLight(0x6fb0ff, 0, 1.8, 2); pantalla.position.set(0.95, 1.05, 0.55);
  var led = new T3.PointLight(0x2b5bff, 0, 1.1, 2); led.position.set(0.95, 0.3, 0.45);
  scene.add(hemi, sun, sun.target, relleno, relleno.target, lampara, pantalla, led);

  // ---- materiales
  var M = {
    pared: lam("#FFEFD6"), canto: lam("#FFFFFF"), blanco: lam("#FFFFFF"), roble: lam("#E2A562"), roble2: lam("#C68A50"), fondoCubo: lam("#96602F"),
    turq: lam("#1FB8C4"), azul: lam("#2F49B8"), mimbre: lam("#C98A3E"), negro: lam("#25272F"), gris: lam("#5B6072"),
    colcha: lam("#4F86C6"), manta: lam("#FFFAEF"), almohada: lam("#6C7690"), colchon: lam("#DCE6F5"), balda: lam("#5A3726"),
    rojo: lam("#E4473C"), amarillo: lam("#FFC93C"), verde: lam("#1FA463"), rosa: lam("#FF8FB1"), crema: lam("#FFF3D6"), caoba: lam("#8A2F22"),
    espejo: lam("#CFE9F2"), cristal: new T3.MeshBasicMaterial({ color: 0xffffff }), visillo: new T3.MeshLambertMaterial({ color: 0xffffff, transparent: true, opacity: 0.5, side: T3.DoubleSide }),
    pantalla: new T3.MeshBasicMaterial({ color: 0x3f8cff }), led: new T3.MeshBasicMaterial({ color: 0x3f6bff }), bombilla: new T3.MeshBasicMaterial({ color: 0xffb066 }),
    barro: lam("#E0703F"), macBlanca: lam("#FFFFFF"), macRoja: lam("#C24A34"), macNegra: lam("#3A3336"), coco: lam("#8A5A34"), tierra: lam("#4A2E20")
  };
  function suelo() {
    var c = document.createElement("canvas"); c.width = c.height = 1024; var x = c.getContext("2d");
    var tonos = ["#E8B070", "#E3A763", "#EDB97C", "#DE9F5B", "#E6AC6A"], n = 8, h = 1024 / n, s = 7;
    var az = function () { s = (s * 16807) % 2147483647; return s / 2147483647; };
    for (var i = 0; i < n; i++) for (var j = -1; j < 3; j++) {
      var x0 = (j + (i % 3) / 3) * 420; x.fillStyle = tonos[Math.floor(az() * 5)]; x.fillRect(x0, i * h, 420, h);
      x.strokeStyle = "rgba(150,88,36,.35)"; x.lineWidth = 3; x.strokeRect(x0, i * h, 420, h);
    }
    var t = new T3.CanvasTexture(c); t.encoding = T3.sRGBEncoding; t.anisotropy = 8; return new T3.MeshPhongMaterial({ map: t, specular: 0x000000, shininess: 1 });
  }

  function add(m, p, sombra) { m.castShadow = sombra !== false; m.receiveShadow = true; (p || scene).add(m); return m; }
  function box(w, h, d, x, y, z, mat, p) { var m = new T3.Mesh(new T3.BoxGeometry(w, h, d), mat); m.position.set(x + w / 2, y + h / 2, z + d / 2); return add(m, p); }
  // caja de cantos redondeados
  function rbox(w, h, d, x, y, z, r, mat, p) {
    r = Math.min(r, w / 2.01, h / 2.01, d / 2.01);
    var a = w - 2 * r, b = h - 2 * r, k = Math.min(r, a / 2, b / 2) * 0.9, s = new T3.Shape();
    s.moveTo(k, 0); s.lineTo(a - k, 0); s.quadraticCurveTo(a, 0, a, k); s.lineTo(a, b - k); s.quadraticCurveTo(a, b, a - k, b);
    s.lineTo(k, b); s.quadraticCurveTo(0, b, 0, b - k); s.lineTo(0, k); s.quadraticCurveTo(0, 0, k, 0);
    var g = new T3.ExtrudeGeometry(s, { depth: d - 2 * r, bevelEnabled: true, bevelSize: r, bevelThickness: r, bevelSegments: 4, curveSegments: 5 });
    var m = new T3.Mesh(g, mat); m.position.set(x + r, y + r, z + r); return add(m, p);
  }
  function cyl(rt, rb, h, x, y, z, mat, p, seg) { var m = new T3.Mesh(new T3.CylinderGeometry(rt, rb, h, seg || 28), mat); m.position.set(x, y + h / 2, z); return add(m, p); }
  function bola(r, x, y, z, mat, p) { var m = new T3.Mesh(new T3.SphereGeometry(r, 20, 14), mat); m.position.set(x, y, z); return add(m, p); }
  function marco(w, h, x, y, z, borde, colores, p, eje) { // cuadro: marco y manchas de color
    var g = new T3.Group(); box(w, h, 0.03, 0, 0, 0, borde, g); var n = colores.length;
    colores.forEach(function (c, i) { box((w - 0.06) / n, h - 0.06, 0.012, 0.03 + i * (w - 0.06) / n, 0.03, 0.026, lam(c), g); });
    g.position.set(x, y, z); if (eje) g.rotation.y = eje; (p || scene).add(g);
  }

  // ---- cuarto
  var base = box(W + 2 * T, 0.16, D + 2 * T, -T, -0.17, -T, M.canto);
  var sue = new T3.Mesh(new T3.PlaneGeometry(W, D), suelo()); sue.rotation.x = -Math.PI / 2; sue.position.set(W / 2, 0.001, D / 2); sue.receiveShadow = true; scene.add(sue);
  var walls = [];
  function wall(n, nx, nz, f) { var g = new T3.Group(); g.name = n; scene.add(g); f(g); walls.push({ group: g, normal: new T3.Vector2(nx, nz) }); }
  function guitarra(g, z, y, s, cuerpo, tapa, mastil, uke) {
    var a = cyl(0.17 * s, 0.17 * s, 0.08, 0, 0, 0, cuerpo, g); a.rotation.z = Math.PI / 2; a.position.set(W - 0.07, y, z);
    var b = cyl(0.13 * s, 0.13 * s, 0.08, 0, 0, 0, cuerpo, g); b.rotation.z = Math.PI / 2; b.position.set(W - 0.07, y + 0.2 * s, z);
    var o = cyl(0.055 * s, 0.055 * s, 0.01, 0, 0, 0, tapa, g); o.rotation.z = Math.PI / 2; o.position.set(W - 0.113, y + 0.11 * s, z);
    box(0.012, 0.03, 0.12 * s, W - 0.12, y - 0.07 * s, z - 0.06 * s, tapa, g);
    box(0.035, (uke ? 0.34 : 0.56) * s, 0.05, W - 0.115, y + 0.24 * s, z - 0.025, mastil, g);
    rbox(0.035, 0.13 * s, 0.085, W - 0.115, y + (uke ? 0.56 : 0.78) * s, z - 0.0425, 0.012, cuerpo, g);
  }
  wall("ventana", 0, -1, function (g) {
    box(V.x0 + T, H, T, -T, 0, -T, M.pared, g); box(W - V.x1 + T, H, T, V.x1, 0, -T, M.pared, g);
    box(V.x1 - V.x0, V.y0, T, V.x0, 0, -T, M.pared, g); box(V.x1 - V.x0, H - V.y1, T, V.x0, V.y1, -T, M.pared, g);
    box(W + 2 * T, 0.02, T, -T, H, -T, M.canto, g); box(W, 0.08, 0.02, 0, 0, 0, M.roble, g);
    var cr = new T3.Mesh(new T3.PlaneGeometry(V.x1 - V.x0, V.y1 - V.y0), M.cristal); cr.position.set((V.x0 + V.x1) / 2, (V.y0 + V.y1) / 2, -T + 0.01); g.add(cr);
    var w = V.x1 - V.x0, h = V.y1 - V.y0;
    [[V.x0 - 0.05, V.y0 - 0.05, w + 0.1, 0.06], [V.x0 - 0.05, V.y1, w + 0.1, 0.06], [V.x0 - 0.05, V.y0, 0.06, h], [V.x1 - 0.01, V.y0, 0.06, h], [(V.x0 + V.x1) / 2 - 0.025, V.y0, 0.05, h]].forEach(function (q) { box(q[2], q[3], 0.05, q[0], q[1], -0.02, M.blanco, g); });
    box(w + 0.3, 0.05, 0.06, V.x0 - 0.15, V.y1 + 0.14, 0.02, M.blanco, g);
    [[V.x0 - 0.12, 0.3], [V.x1 - 0.18, 0.3]].forEach(function (q) { var v = new T3.Mesh(new T3.PlaneGeometry(q[1], h + 0.32, 12, 1), M.visillo); var p = v.geometry.attributes.position; for (var i = 0; i < p.count; i++) p.setZ(i, Math.sin(p.getX(i) * 60) * 0.018); v.geometry.computeVertexNormals(); v.position.set(q[0] + q[1] / 2, (V.y0 + V.y1) / 2, 0.075); g.add(v); });
    marco(0.44, 0.34, 0.48, 1.42, 0, M.roble2, ["#3B7DD8", "#F2B33D", "#E2703A", "#3B7DD8"], g);
    marco(0.16, 0.2, 2.5, 1.5, 0, M.verde, ["#BFE8C8"], g); marco(0.2, 0.15, 2.46, 1.22, 0, M.amarillo, ["#A5482F", "#6B2A1E"], g);
  });
  wall("fondo", 0, 1, function (g) {
    box(W + 2 * T, H, T, -T, 0, D, M.pared, g); box(W + 2 * T, 0.02, T, -T, H, D, M.canto, g);
    box(0.8, 2.03, 0.04, 0.5, 0, D - 0.04, M.blanco, g); box(0.03, 0.03, 0.1, 1.2, 1.0, D - 0.12, M.negro, g);
    box(1.2, 2.25, 0.05, 1.55, 0, D - 0.05, M.blanco, g); box(0.014, 2.15, 0.02, 2.143, 0.05, D - 0.065, M.gris, g);
    bola(0.022, 2.08, 1.05, D - 0.07, M.amarillo, g); bola(0.022, 2.22, 1.05, D - 0.07, M.amarillo, g);
  });
  wall("izquierda", -1, 0, function (g) { box(T, H, D, -T, 0, 0, M.pared, g); box(T, 0.02, D + 2 * T, -T, H, -T, M.canto, g); box(0.02, 0.08, D, 0, 0, 0, M.roble, g); });
  wall("derecha", 1, 0, function (g) {
    box(T, H, D, W, 0, 0, M.pared, g); box(T, 0.02, D + 2 * T, W, H, -T, M.canto, g); box(0.02, 0.08, D, W - 0.02, 0, 0, M.roble, g);
    guitarra(g, 0.42, 1.18, 1.0, M.negro, M.turq, M.balda); guitarra(g, 0.8, 1.24, 0.9, M.crema, M.negro, M.balda);
    guitarra(g, 1.1, 1.5, 0.58, M.amarillo, M.verde, M.balda, true); guitarra(g, 1.36, 1.04, 0.95, M.caoba, M.negro, M.balda);
    rbox(0.22, 0.045, 0.6, W - 0.22, 1.6, 1.58, 0.01, M.balda, g); rbox(0.22, 0.045, 0.6, W - 0.22, 1.82, 2.24, 0.01, M.balda, g);
    box(0.03, 0.27, 0.27, W - 0.06, 1.65, 1.8, M.rosa, g); box(0.03, 0.27, 0.27, W - 0.06, 1.865, 2.5, M.barro, g);
    cyl(0.03, 0.03, 0.15, W - 0.11, 1.865, 2.36, M.caoba, g); cyl(0.012, 0.022, 0.07, W - 0.11, 2.015, 2.36, M.caoba, g);
    rbox(0.03, 1.4, 0.4, W - 0.035, 0.3, 1.98, 0.014, M.negro, g); rbox(0.02, 1.34, 0.34, W - 0.048, 0.33, 2.01, 0.009, M.espejo, g);
  });

  // Escritorio y mueble
  rbox(1.72, 0.05, 0.62, 0.44, 0.71, 0.02, 0.012, M.roble); [[2.08, 0.55], [2.08, 0.06], [0.5, 0.55]].forEach(function (q) { cyl(0.022, 0.022, 0.71, q[0], 0, q[1], M.blanco); });
  rbox(0.62, 0.37, 0.03, 0.6, 0.92, 0.12, 0.01, M.negro); box(0.57, 0.32, 0.006, 0.625, 0.945, 0.15, M.pantalla); cyl(0.02, 0.02, 0.16, 0.91, 0.76, 0.13, M.negro); cyl(0.11, 0.11, 0.014, 0.91, 0.76, 0.15, M.negro);
  rbox(0.4, 0.022, 0.13, 0.72, 0.762, 0.36, 0.008, M.negro); rbox(0.06, 0.025, 0.1, 1.17, 0.762, 0.37, 0.01, M.amarillo); cyl(0.035, 0.03, 0.09, 1.99, 0.762, 0.46, M.blanco);
  rbox(0.22, 0.47, 0.46, 0.62, 0, 0.08, 0.02, M.negro); [0.14, 0.32].forEach(function (y) { var c = cyl(0.07, 0.07, 0.008, 0, 0, 0, M.led); c.rotation.x = Math.PI / 2; c.position.set(0.73, y, 0.545); });
  var escG = scene; scene = walls[2].group;
  box(0.42, 0.04, 0.95, 0, 0.6, 0.04, M.roble); box(0.42, 0.04, 0.95, 0, 0, 0.04, M.roble); [0.04, 0.5, 0.955].forEach(function (z) { box(0.42, 0.6, 0.035, 0, 0.02, z, M.roble); }); box(0.02, 0.6, 0.93, 0, 0.02, 0.05, M.fondoCubo);
  [0.33, 0.05].forEach(function (y, i) { box(0.37, 0.25, 0.4, 0.04, y, 0.55, i ? M.mimbre : M.blanco); });
  rbox(0.05, 0.62, 1.05, 0.12, 0.7, 0.06, 0.012, M.negro); box(0.14, 0.03, 0.3, 0.1, 0.64, 0.42, M.negro);
  cyl(0.09, 0.1, 0.02, 0.2, 0, 1.13, M.negro); cyl(0.012, 0.012, 1.62, 0.2, 0.02, 1.13, M.negro); var bo = cyl(0.06, 0.1, 0.17, 0.2, 1.6, 1.13, M.bombilla); bo.castShadow = false; lampara.position.set(0.42, 1.72, 1.15); lampara.distance = 4.6;
  // Estantería 4×4
  var z0 = 1.28, L = 1.47, c4 = L / 4, i;
  for (i = 0; i <= 4; i++) { box(0.39, 0.035, L + 0.035, 0, c4 * i, z0, M.roble); box(0.39, L, 0.035, 0, 0.017, z0 + c4 * i, M.roble); } box(0.02, L, L, 0, 0.017, z0 + 0.017, M.fondoCubo);
  // columna 0 = la de la puerta; fila 0 = arriba
  function cubo(c, f, mat, prof) { var q = rbox(prof || 0.34, c4 - 0.05, c4 - 0.05, 0.03, (3 - f) * c4 + 0.036, z0 + (3 - c) * c4 + 0.043, 0.012, mat); return q; }
  cubo(0, 0, M.turq); cubo(1, 0, M.turq); cubo(1, 1, M.turq); cubo(1, 3, M.turq); cubo(1, 2, M.mimbre); cubo(2, 2, M.azul);
  [0, 1].forEach(function (k) { rbox(0.34, c4 / 2 - 0.035, c4 - 0.05, 0.03, 3 * c4 + 0.036 + k * (c4 / 2 - 0.02), z0 + 0.043, 0.01, M.blanco); });
  function libros(c, f, lista) { var z = z0 + (3 - c) * c4 + 0.05; lista.forEach(function (q) { box(0.24, q[1], q[0], 0.06, (3 - f) * c4 + 0.036, z, M[q[2]]); z += q[0] + 0.004; }); }
  libros(2, 0, [[0.05, 0.26, "azul"], [0.04, 0.24, "rojo"], [0.05, 0.28, "negro"], [0.04, 0.22, "amarillo"], [0.06, 0.25, "rojo"]]); libros(0, 2, [[0.05, 0.2, "colcha"], [0.03, 0.24, "blanco"], [0.05, 0.18, "rosa"], [0.04, 0.23, "verde"]]);
  libros(3, 2, [[0.09, 0.14, "mimbre"], [0.06, 0.2, "verde"]]); libros(0, 1, [[0.13, 0.12, "gris"], [0.08, 0.17, "rosa"]]); libros(2, 3, [[0.06, 0.22, "amarillo"], [0.05, 0.25, "azul"]]);
  cyl(0.04, 0.04, 0.17, 0.2, L + 0.035, 1.42, M.blanco); cyl(0.018, 0.018, 0.04, 0.2, L + 0.205, 1.42, M.rojo); cyl(0.035, 0.035, 0.12, 0.14, L + 0.035, 1.56, M.verde); cyl(0.04, 0.04, 0.1, 0.26, L + 0.035, 1.6, M.espejo);
  box(0.24, 0.04, 0.32, 0.07, L + 0.035, 1.84, M.crema); box(0.2, 0.035, 0.28, 0.09, L + 0.075, 1.86, M.colcha);
  scene = escG;
  // Silla
  [0, 1, 2, 3, 4].forEach(function (k) { var a = k * 1.2566, p = rbox(0.28, 0.035, 0.05, 0, 0, 0, 0.012, M.negro); p.geometry.translate(0, 0, -0.012); p.position.set(1.0, 0.05, 1.05); p.rotation.y = a; bola(0.03, 1.0 + Math.cos(a) * 0.28, 0.03, 1.05 - Math.sin(a) * 0.28, M.gris); });
  cyl(0.03, 0.03, 0.36, 1.0, 0.07, 1.05, M.gris); rbox(0.5, 0.11, 0.5, 0.75, 0.42, 0.8, 0.045, M.negro); rbox(0.3, 0.03, 0.42, 0.85, 0.515, 0.84, 0.012, M.azul);
  rbox(0.48, 0.82, 0.11, 0.76, 0.5, 1.25, 0.05, M.negro); rbox(0.07, 0.6, 0.03, 0.8, 0.62, 1.235, 0.012, M.azul); rbox(0.07, 0.6, 0.03, 1.13, 0.62, 1.235, 0.012, M.azul);
  [0.7, 1.23].forEach(function (x) { rbox(0.07, 0.05, 0.32, x, 0.68, 0.87, 0.02, M.negro); cyl(0.018, 0.018, 0.2, x + 0.035, 0.5, 1.03, M.gris); });
  // Cama
  rbox(0.98, 0.24, 2.0, W - 1.0, 0.04, 0.05, 0.03, M.roble); rbox(0.96, 0.2, 1.96, W - 0.99, 0.24, 0.07, 0.07, M.colchon); rbox(1.02, 0.2, 1.42, W - 1.03, 0.29, 0.64, 0.06, M.colcha); rbox(1.035, 0.2, 0.5, W - 1.04, 0.3, 0.86, 0.06, M.manta);
  var al = rbox(0.66, 0.15, 0.36, W - 0.84, 0.43, 0.13, 0.07, M.almohada); al.rotation.x = -0.12; var al2 = rbox(0.42, 0.13, 0.3, W - 0.7, 0.5, 0.3, 0.06, M.amarillo); al2.rotation.x = -0.35;
  // Mancuerna
  [-0.13, 0.13].forEach(function (k) { var c = cyl(0.075, 0.075, 0.09, 0, 0, 0, M.negro, null, 12); c.rotation.z = Math.PI / 2; c.position.set(2.5 + k, 0.075, 2.62); }); var ba = cyl(0.016, 0.016, 0.24, 0, 0, 0, M.gris); ba.rotation.z = Math.PI / 2; ba.position.set(2.5, 0.075, 2.62);

  // ---- plantas: hojas instanciadas con doblez y dos tonos
  function hojaGeo(tipo) {
    var s = new T3.Shape();
    if (tipo === "corazon" || tipo === "agujeros") { s.moveTo(0, 0.04); s.bezierCurveTo(-0.12, -0.1, -0.44, -0.04, -0.42, 0.3); s.bezierCurveTo(-0.4, 0.62, -0.12, 0.84, 0, 1); s.bezierCurveTo(0.12, 0.84, 0.4, 0.62, 0.42, 0.3); s.bezierCurveTo(0.44, -0.04, 0.12, -0.1, 0, 0.04); }
    else { var a = tipo === "tira" ? 0.09 : 0.21; s.moveTo(0, 0); s.bezierCurveTo(-a, 0.12, -a * 1.25, 0.6, 0, 1); s.bezierCurveTo(a * 1.25, 0.6, a, 0.12, 0, 0); }
    if (tipo === "agujeros") [[-0.2, 0.22, 0.9], [-0.22, 0.42, 0.7], [-0.13, 0.62, 0.5], [0.2, 0.22, -0.9], [0.22, 0.42, -0.7], [0.13, 0.62, -0.5]].forEach(function (q) { var h = new T3.Path(); h.absellipse(q[0], q[1], 0.1, 0.038, 0, 6.283, true, q[2] > 0 ? -0.6 : 0.6); s.holes.push(h); });
    var g = new T3.ShapeGeometry(s, 8), p = g.attributes.position, c = [];
    for (var i = 0; i < p.count; i++) { var x = p.getX(i), y = p.getY(i); p.setZ(i, Math.abs(x) * 0.35 - y * y * 0.22); var k = x < -0.001 ? 1 : x > 0.001 ? 0.74 : 0.87; c.push(k, k, k); }
    g.setAttribute("color", new T3.Float32BufferAttribute(c, 3)); g.computeVertexNormals(); return g;
  }
  var GEO = {}; var hojaMat = new T3.MeshLambertMaterial({ color: 0xffffff, vertexColors: true, side: T3.DoubleSide });
  function Hojas(tipo) { this.t = tipo; this.l = []; }
  Hojas.prototype.pon = function (p, dir, nor, tam, color, ancho) {
    var y = dir.clone().normalize(), x = new T3.Vector3().crossVectors(y, nor).normalize(), z = new T3.Vector3().crossVectors(x, y);
    var m = new T3.Matrix4().makeBasis(x.multiplyScalar(tam * (ancho || 1)), y.multiplyScalar(tam), z.multiplyScalar(tam)); m.setPosition(p); this.l.push([m, col(color)]);
  };
  Hojas.prototype.en = function (g) {
    var geo = GEO[this.t] || (GEO[this.t] = hojaGeo(this.t)), im = new T3.InstancedMesh(geo, hojaMat, this.l.length);
    this.l.forEach(function (q, i) { im.setMatrixAt(i, q[0]); im.setColorAt(i, q[1]); }); im.castShadow = true; im.receiveShadow = false; im.frustumCulled = false; im.userData.hojas = this.l; im.userData.tipo = this.t; g.add(im);
  };
  var v3 = function (x, y, z) { return new T3.Vector3(x, y, z); }, UP = v3(0, 1, 0);
  function tallo(pts, r, mat, g) { var m = new T3.Mesh(new T3.TubeGeometry(new T3.CatmullRomCurve3(pts), 14, r, 5), mat); return add(m, g); }
  function maceta(g, r, h, mat) { cyl(r, r * 0.78, h, 0, 0, 0, mat, g); cyl(r * 1.08, r * 1.08, h * 0.16, 0, h * 0.86, 0, mat, g); cyl(r * 0.96, r * 0.96, 0.01, 0, h * 1.015, 0, M.tierra, g); }
  var FORMA = {
    espatifilo: function (g) {
      maceta(g, 0.115, 0.17, M.macBlanca); var h = new Hojas("lanza"), f = new Hojas("lanza");
      for (var i = 0; i < 26; i++) { var a = i * 2.4, k = i / 26, o = v3(Math.sin(a), 0, Math.cos(a)), d = o.clone().multiplyScalar(0.35 + (1 - k) * 0.95).add(v3(0, 0.9, 0)); h.pon(o.clone().multiplyScalar(0.03).setY(0.17 + k * 0.09), d, o.clone().multiplyScalar(-1).add(v3(0, 0.9, 0)), 0.24 + (i % 3) * 0.035, i % 3 ? "#1F9A5B" : "#38BD73", 1.05); }
      [0.4, 2.4, 4.5].forEach(function (a, i) { var x = Math.sin(a) * 0.09, z = Math.cos(a) * 0.09, y = 0.5 + i * 0.045; tallo([v3(0, 0.18, 0), v3(x * 0.4, 0.36, z * 0.4), v3(x, y, z)], 0.006, lam("#5FCB7E"), g); f.pon(v3(x, y, z), v3(x * 0.6, 1, z * 0.6), v3(x, 0.1, z), 0.15, "#FFFFFF", 1.5); var e = cyl(0.009, 0.011, 0.07, x * 1.12, y + 0.02, z * 1.12, M.amarillo, g, 8); });
      h.en(g); f.en(g);
    },
    monstera: function (g) {
      maceta(g, 0.12, 0.19, M.barro); cyl(0.028, 0.03, 0.98, 0, 0.17, 0, M.coco, g, 10); var h = new Hojas("agujeros");
      for (var i = 0; i < 24; i++) { var a = i * 2.39, y = 0.25 + i * 0.037, o = v3(Math.sin(a), 0, Math.cos(a)), p = o.clone().multiplyScalar(0.075).setY(y); h.pon(p, o.clone().multiplyScalar(0.9).add(v3(0, i > 20 ? 0.9 : -0.25, 0)), o.clone().multiplyScalar(0.5).add(UP), 0.17 + (i % 4) * 0.018, i % 3 ? "#128A54" : "#3CC172", 0.95); }
      h.en(g);
    },
    colgante: function (g) {
      maceta(g, 0.12, 0.13, M.barro); for (var q = 0; q < 3; q++) { var b = q * 2.09; tallo([v3(Math.sin(b) * 0.12, 0.12, Math.cos(b) * 0.12), v3(Math.sin(b) * 0.06, 0.35, Math.cos(b) * 0.06), v3(0, 0.6, 0)], 0.004, M.balda, g); }
      var h = new Hojas("corazon");
      for (var s = 0; s < 9; s++) { var a = s * 0.698, L2 = 0.4 + (s * 7 % 5) * 0.13, o = v3(Math.sin(a), 0, Math.cos(a)), pts = [v3(0, 0.13, 0), o.clone().multiplyScalar(0.13).setY(0.15), o.clone().multiplyScalar(0.18).setY(-L2 * 0.4), o.clone().multiplyScalar(0.15).setY(-L2)]; tallo(pts, 0.004, lam("#3FA85C"), g); var c = new T3.CatmullRomCurve3(pts); var n = Math.round(6 + L2 * 11); for (var k = 0; k < n; k++) { var p = c.getPoint(0.18 + 0.82 * k / (n - 1)), sg = k % 2 ? 1 : -1, l = v3(o.z * sg, 0, -o.x * sg); h.pon(p, l.multiplyScalar(0.8).add(v3(o.x * 0.5, -0.75, o.z * 0.5)), o.clone().add(v3(0, 0.35, 0)), 0.105 + (k % 3) * 0.012, (s + k) % 3 ? "#5DBB3F" : "#A6E05A", 1); } }
      for (var i = 0; i < 12; i++) { var e = i * 0.9, w = v3(Math.sin(e), 0, Math.cos(e)); h.pon(w.clone().multiplyScalar(0.03).setY(0.15), w.clone().add(v3(0, 0.55, 0)), v3(-w.x, 1.2, -w.z), 0.12, i % 2 ? "#5DBB3F" : "#8FD650", 1); } h.en(g);
    },
    balda: function (g) {
      maceta(g, 0.062, 0.09, M.macBlanca); var h = new Hojas("corazon");
      for (var i = 0; i < 13; i++) { var a = i * 2.4, o = v3(Math.sin(a), 0, Math.cos(a)); h.pon(o.clone().multiplyScalar(0.02).setY(0.1 + i * 0.004), o.clone().add(v3(0, 0.7, 0)), v3(-o.x, 1.2, -o.z), 0.115, i % 2 ? "#6CC63F" : "#B4EA62", 1); }
      for (var s = 0; s < 3; s++) { var z = (s - 1) * 0.07, L2 = 0.2 + s * 0.07, c = new T3.CatmullRomCurve3([v3(0, 0.1, z * 0.4), v3(-0.09, 0.09, z), v3(-0.12, -L2, z * 1.4)]); add(new T3.Mesh(new T3.TubeGeometry(c, 10, 0.0035, 5), lam("#3FA85C")), g); for (var k = 0; k < 6; k++) { var p = c.getPoint(0.3 + 0.7 * k / 5); h.pon(p, v3(-0.3, -0.6, k % 2 ? 0.8 : -0.8), v3(-1, 0.3, 0), 0.085, k % 2 ? "#6CC63F" : "#B4EA62", 1); } } h.en(g);
    },
    lengua: function (g) {
      maceta(g, 0.125, 0.2, M.macNegra); var b = new Hojas("tira"), h = new Hojas("tira");
      for (var i = 0; i < 12; i++) { var a = i * 2.4, r = 0.03 + (i % 4) * 0.014, o = v3(Math.sin(a), 0, Math.cos(a)), t = 0.46 + ((i * 5) % 7) * 0.05, d = o.clone().multiplyScalar(0.2 + (i % 3) * 0.06).add(UP), n = v3(Math.sin(a + 0.8), 0.1, Math.cos(a + 0.8)); var p = o.clone().multiplyScalar(r).setY(0.19); b.pon(p, d, n, t, "#F5DE4E", 1.5); h.pon(p.clone().addScaledVector(n, 0.004), d, n, t * 0.97, i % 2 ? "#1D8A5A" : "#2FAE72", 0.95); h.pon(p.clone().addScaledVector(n, -0.004), d, n, t * 0.97, "#1D8A5A", 0.95); }
      b.en(g); h.en(g);
    },
    areca: function (g) {
      maceta(g, 0.165, 0.28, M.macRoja); var h = new Hojas("tira"), tm = lam("#C9C04A");
      for (var f = 0; f < 15; f++) { var a = f * 2.4, k = f / 15, al = 0.28 + k * 0.34, top = 1.52 - k * 0.55, o = v3(Math.sin(a), 0, Math.cos(a)); if (o.x > 0.45) { al *= 0.45; } if (o.z > 0.55) { al *= 0.6; }
        var c = new T3.CatmullRomCurve3([o.clone().multiplyScalar(0.04).setY(0.28), o.clone().multiplyScalar(0.09).setY(0.28 + (top - 0.28) * 0.6), o.clone().multiplyScalar(al * 0.55).setY(top), o.clone().multiplyScalar(al).setY(top - 0.12 - k * 0.12)]); add(new T3.Mesh(new T3.TubeGeometry(c, 16, 0.009, 5), tm), g);
        for (var i = 0; i < 15; i++) { var t = 0.42 + 0.58 * i / 14, p = c.getPoint(t), tan = c.getTangent(t); [-1, 1].forEach(function (s) { var l = new T3.Vector3().crossVectors(tan, UP).normalize().multiplyScalar(s); h.pon(p, l.multiplyScalar(0.9).addScaledVector(tan, 0.75).add(v3(0, -0.1, 0)), UP.clone().addScaledVector(o, -0.3), 0.27 * (1 - Math.abs(i / 14 - 0.35) * 0.75), (i + f) % 3 ? "#3FAF4E" : "#8ED34C", 0.85); }); } }
      h.en(g);
    }
  };
  var PL = { espatifilo: ["espatifilo", 1.42, 0.76, 0.3, 0.62], monstera: ["monstera", 1.78, 0.76, 0.28, 1.2], poto: ["colgante", 0.3, 1.86, 0.34, 0.3], lengua: ["lengua", 2.9, 0, 2.16, 0.85], areca: ["areca", 2.8, 0, 2.6, 1.6], "poto-balda": ["balda", 2.98, 1.645, 1.7, 0.25] };
  var grupos = {};
  Object.keys(PL).forEach(function (id) { var q = PL[id], g = new T3.Group(); g.position.set(q[1], q[2], q[3]); g.userData.id = id; FORMA[q[0]](g); (id === "poto-balda" ? walls[3].group : scene).add(g); grupos[id] = g; });
  // Sed: cada hoja cae desde su base, se encoge un poco y amarillea. 0 = bien regada, 1 = mustia del todo
  var CAE = { espatifilo: 0.95, monstera: 0.7, poto: 0.45, lengua: 0.34, areca: 0.6, "poto-balda": 0.75 }, SECO = col("#B9963F"), sedes = {};
  function mustiar(id, s) {
    var abajo = v3(0, -1, 0), nc = new T3.Color();
    grupos[id].traverse(function (im) {
      if (!im.userData.hojas) return;
      im.userData.hojas.forEach(function (q, i) {
        var x = v3(0, 0, 0), y = v3(0, 0, 0), z = v3(0, 0, 0); q[0].extractBasis(x, y, z); var lx = x.length(), ly = y.length(), lz = z.length();
        var t = s * CAE[id] * (0.75 + (i * 7 % 5) * 0.12); y.normalize().lerp(abajo, Math.min(0.92, t)).normalize(); z.normalize(); x.crossVectors(y, z); if (x.lengthSq() < 1e-4) x.set(1, 0, 0); x.normalize(); z.crossVectors(x, y).normalize();
        var e = 1 - s * 0.14, m = new T3.Matrix4().makeBasis(x.multiplyScalar(lx * e * (1 - s * 0.18)), y.multiplyScalar(ly * e), z.multiplyScalar(lz * e)); m.setPosition(q[0].elements[12], q[0].elements[13], q[0].elements[14]);
        im.setMatrixAt(i, m); im.setColorAt(i, nc.copy(q[1]).lerp(SECO, s * (0.4 + (i * 3 % 4) * 0.12)));
      });
      im.instanceMatrix.needsUpdate = true; if (im.instanceColor) im.instanceColor.needsUpdate = true;
    });
  }
  // Lluvia detrás del cristal
  var gotas = [], NG = 46, lluG = new T3.BufferGeometry(), lluP = new Float32Array(NG * 6);
  for (i = 0; i < NG; i++) gotas.push([V.x0 + 0.03 + (i * 0.618 % 1) * (V.x1 - V.x0 - 0.06), (i * 0.377 % 1), 0.7 + (i * 0.271 % 1) * 0.6, 0.07 + (i * 0.731 % 1) * 0.07]);
  lluG.setAttribute("position", new T3.BufferAttribute(lluP, 3)); var lluM = new T3.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.85 }), llu = new T3.LineSegments(lluG, lluM); llu.visible = false; llu.frustumCulled = false; walls[0].group.add(llu);
  function llover(ms) { var h = V.y1 - V.y0; gotas.forEach(function (q, k) { var p = (q[1] + ms * 0.0011 * q[2]) % 1, y = V.y1 - p * h, y2 = Math.max(V.y0, y - q[3]); lluP.set([q[0], y, -T + 0.016, q[0] - 0.012, y2, -T + 0.016], k * 6); }); lluG.attributes.position.needsUpdate = true; }
  // la hoja del suelo hasta el techo del poto
  tallo([v3(0.3, 2.46, 0.34), v3(0.3, 2.53, 0.34), v3(0.3, 2.6, 0.34)], 0.005, M.balda, scene);

  // ---- luz según la hora
  var LUZ = {
    dia: { fondo: ["#7FDCC4", "#E9F7A2"], cielo: "#FFFFFF", suelo: "#FFF6EE", h: 0.95, sol: "#FFE9B8", s: 1.15, pos: [0.2, 3.4, -3.6], re: 0.34, cristal: "#D6F4FF", lam: 0.0, pan: 0.1, led: 0.15 },
    tarde: { fondo: ["#FFB35C", "#FF7F8E"], cielo: "#FFEBDD", suelo: "#FFC9B0", h: 0.8, sol: "#FF9A3D", s: 1.3, pos: [4.6, 2.7, -3.2], re: 0.3, cristal: "#FFD08A", lam: 0.5, pan: 0.2, led: 0.3 },
    noche: { fondo: ["#27337A", "#0D1440"], cielo: "#A9B4FF", suelo: "#7A6BD8", h: 0.62, sol: "#8FA6FF", s: 0.3, pos: [0.4, 3.6, -3.4], re: 0.12, cristal: "#3B57C9", lam: 1.75, pan: 0.9, led: 2 }
  };
  var api = {}, theta = op.giro == null ? 0.75 : op.giro, meta = theta, vel = 0, zoom = 1, zMeta = 1, centro = v3(W / 2, 1.02, D / 2), cMeta = centro.clone(), sel = null, actual = "dia";
  var mojado = false, fondoAhora = null, parado = false;
  api.fondo = function () { return fondoAhora || LUZ[actual].fondo; };
  api.lluvia = function (v) { mojado = !!v; llu.visible = mojado; llover(0); return api.momento(actual); };
  api.parado = function (v) { parado = !!v; sucio = true; };
  api.sed = function (o, ya) { Object.keys(o || {}).forEach(function (id) { if (!grupos[id]) return; var q = sedes[id] || (sedes[id] = { s: 0, m: 0, n: true }); q.m = o[id]; if (q.n || ya || op.foto) { q.n = false; if (q.s !== q.m) { q.s = q.m; mustiar(id, q.s); renderer.shadowMap.needsUpdate = true; sucio = true; } } }); };
  api.momento = function (n) {
    actual = n; var l = LUZ[n], ll = mojado ? { dia: ["#9DB9C8", 0.3, ["#8FB9C4", "#D5E3D0"]], tarde: ["#B79AA0", 0.35, ["#C79A86", "#B9788A"]], noche: ["#2A3F8E", 0.6, l.fondo] }[n] : null; hemi.color = col(l.cielo); hemi.groundColor = col(l.suelo); hemi.intensity = l.h; sun.color = col(l.sol); sun.intensity = l.s * (ll ? ll[1] : 1); sun.position.set(l.pos[0], l.pos[1], l.pos[2]); sun.target.position.set(W / 2, 0.2, D / 2);
    relleno.intensity = l.re; M.cristal.color = col(ll ? ll[0] : l.cristal); lluM.color = col(n === "noche" ? "#9FB4FF" : "#FFFFFF"); lampara.intensity = l.lam; pantalla.intensity = l.pan; led.intensity = l.led; M.bombilla.color = col(l.lam > 0.3 ? "#FFC27A" : "#FFE7CC"); renderer.shadowMap.needsUpdate = true; sucio = true; fondoAhora = ll ? ll[2] : l.fondo; return fondoAhora;
  };
  api.pared = function (c) { M.pared.color = col(c); sucio = true; };
  api.girar = function (t) { var d = t - theta; meta = theta + Math.atan2(Math.sin(d), Math.cos(d)); vel = 0; if (op.foto) theta = t; };
  api.planta = function (id) { sel = id; fMeta = id ? fp : fn; sucio = true; if (!id) { cMeta.set(W / 2, 1.02, D / 2); zMeta = 1; return; } var p = grupos[id].getWorldPosition(v3(0, 0, 0)); cMeta.set(p.x, p.y + PL[id][4] * (id === "poto" ? -0.6 : 0.42), p.z); zMeta = { "poto-balda": 3.8, areca: 2, monstera: 2.6 }[id] || 3; if (op.foto) { centro.copy(cMeta); zoom = zMeta; } };
  // Medio ancho visible en metros y altura de la pantalla (0 arriba, 1 abajo) donde queda el centro del cuarto
  var MEDIO = 2.22, alto = 1, fn = op.centro || 0.5, fp = op.centro || 0.5, fMeta = fn, f = fn;
  api.centros = function (normal, planta) { fn = normal; fp = planta; var antes = fMeta; fMeta = sel ? fp : fn; if (Math.abs(antes - fMeta) > 0.001 && !sel) f = fMeta; sucio = true; };
  function tam() { var w = canvas.clientWidth, h = canvas.clientHeight; if (!w || !h) return; renderer.setSize(w, h, false); alto = h / w; sucio = true; }
  api.pintar = function () {
    var s = MEDIO / zoom, hh = 2 * s * alto; camera.left = -s; camera.right = s; camera.top = hh * f; camera.bottom = -hh * (1 - f); camera.updateProjectionMatrix(); var E = 0.6, d = v3(Math.sin(theta) * Math.cos(E), Math.sin(E), Math.cos(theta) * Math.cos(E)); camera.position.copy(centro).addScaledVector(d, 10); camera.lookAt(centro);
    relleno.position.copy(centro).addScaledVector(d, 6).add(v3(1.5, 1, 0)); relleno.target.position.copy(centro);
    var vi = new T3.Vector2(Math.sin(theta), Math.cos(theta)); walls.forEach(function (w) { var v = w.normal.dot(vi) < -0.05; if (v !== w.group.visible) { w.group.visible = v; renderer.shadowMap.needsUpdate = true; } }); renderer.render(scene, camera);
  };
  api.tam = tam; api.momento(op.momento || "dia"); tam();
  if (op.foto) return api;

  // ---- dedos y bucle
  var cuadro = 0, dedo = false, lx = 0, lt = 0, mov = 0, vivo = true, pausa = matchMedia("(prefers-reduced-motion: reduce)");
  canvas.style.touchAction = "none";
  canvas.addEventListener("pointerdown", function (e) { dedo = true; lx = e.clientX; lt = performance.now(); mov = 0; vel = 0; try { canvas.setPointerCapture(e.pointerId); } catch (x) {} });
  canvas.addEventListener("pointermove", function (e) { if (!dedo) return; var dx = e.clientX - lx, n = performance.now(); mov += Math.abs(dx); theta -= dx * 0.01; meta = theta; vel = -dx * 0.01 / Math.max(1, n - lt) * 16; lx = e.clientX; lt = n; });
  canvas.addEventListener("pointercancel", function () { dedo = false; });
  canvas.addEventListener("pointerup", function (e) {
    dedo = false; if (mov > 6) return; var r = canvas.getBoundingClientRect(), rc = new T3.Raycaster(); rc.setFromCamera(new T3.Vector2((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2), camera);
    var q = rc.intersectObjects(Object.keys(grupos).filter(function (k) { return grupos[k].parent.visible; }).map(function (k) { return grupos[k]; }), true), id = null; if (q.length) { var o = q[0].object; while (o && !o.userData.id) o = o.parent; id = o && o.userData.id; }
    if (op.alTocar) op.alTocar(id);
  });
  function bucle() {
    if (!vivo) return;
    if (parado) { setTimeout(bucle, 250); return; } // hay otra pantalla encima
    var k = pausa.matches ? 1 : 0.1;
    if (canvas.clientWidth && Math.abs(canvas.width - Math.floor(canvas.clientWidth * renderer.getPixelRatio())) + Math.abs(canvas.height - Math.floor(canvas.clientHeight * renderer.getPixelRatio())) > 2) tam();
    if (!dedo) { if (Math.abs(vel) > 0.0005) { theta += vel; meta = theta; vel *= 0.93; } else { vel = 0; theta += (meta - theta) * k; } }
    zoom += (zMeta - zoom) * k; f += (fMeta - f) * k; centro.lerp(cMeta, k);
    // Al regar, las hojas se levantan poco a poco
    Object.keys(sedes).forEach(function (id) { var q = sedes[id]; if (q.s === q.m) return; q.s = pausa.matches || Math.abs(q.m - q.s) < 0.006 ? q.m : q.s + (q.m - q.s) * 0.035; mustiar(id, q.s); if (q.s === q.m || ++cuadro % 5 === 0) renderer.shadowMap.needsUpdate = true; sucio = true; });
    if (mojado && walls[0].group.visible && !pausa.matches) { llover(performance.now()); sucio = true; }
    // Quieto no se vuelve a pintar: el móvil descansa
    if (sucio || dedo || vel || Math.abs(meta - theta) > 0.0004 || Math.abs(zMeta - zoom) > 0.0008 || Math.abs(fMeta - f) > 0.0004 || centro.distanceTo(cMeta) > 0.0008) { sucio = false; api.pintar(); }
    requestAnimationFrame(bucle);
  }
  api.parar = function () { vivo = false; renderer.dispose(); }; bucle(); return api;
};

// ---- enlace con la app
(function () {
  "use strict";
  var enviar = function (m) { if (window.ReactNativeWebView) window.ReactNativeWebView.postMessage(JSON.stringify(m)); else window.dispatchEvent(new CustomEvent("escena", { detail: m })); };
  // Giro desde el que cada planta se ve sin nada delante
  var GIRO = { espatifilo: 0.62, monstera: 0.62, poto: 0.75, areca: -0.75, lengua: -2.1, "poto-balda": -0.85 };
  var cuarto = null, antes = {};
  window.recibir = function (d) {
    var lienzo = document.getElementById("escena");
    if (!cuarto) {
      cuarto = window.crearCuarto(lienzo, { momento: d.momento, centro: d.centro, giro: d.momento === "noche" ? -0.75 : 0.75, alTocar: function (id) { enviar({ tipo: "tocar", id: id }); } });
      lienzo.style.background = "linear-gradient(" + cuarto.fondo().join(",") + ")";
      antes.momento = d.momento;
    }
    cuarto.centros(d.centro, d.centroPlanta);
    if (d.momento !== antes.momento) lienzo.style.background = "linear-gradient(" + cuarto.momento(d.momento).join(",") + ")";
    if (!!d.lluvia !== !!antes.lluvia) lienzo.style.background = "linear-gradient(" + cuarto.lluvia(d.lluvia).join(",") + ")";
    cuarto.sed(d.sed); cuarto.parado(d.parado);
    if (d.pared !== antes.pared) cuarto.pared(d.pared);
    if (d.seleccion !== (antes.seleccion || null)) { cuarto.planta(d.seleccion || null); if (d.seleccion) cuarto.girar(GIRO[d.seleccion]); }
    antes = { lluvia: d.lluvia, momento: d.momento, pared: d.pared, seleccion: d.seleccion || null };
  };
  enviar({ tipo: "listo" });
})();
