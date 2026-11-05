// Compila el núcleo TypeScript a módulos de navegador en docs/lib.
// Uso: node scripts/construir-web.js   (requiere typescript; npx tsc)
const { execSync } = require("child_process");
const fs = require("fs");
const path = require("path");

const raiz = path.join(__dirname, "..");
const salida = path.join(raiz, "docs", "lib");
fs.rmSync(salida, { recursive: true, force: true });

const config = {
  compilerOptions: {
    target: "ES2022",
    module: "ES2022",
    moduleResolution: "bundler",
    lib: ["ES2022", "DOM"],
    types: [],
    strict: true,
    skipLibCheck: true,
    rootDir: "src",
    outDir: "docs/lib",
  },
  files: [
    "src/calculo.ts",
    "src/fechas.ts",
    "src/core/datos-iniciales.ts",
    "src/core/weather.ts",
    "src/escena/plantas3d.ts",
  ],
};
const archivoConfig = path.join(raiz, "tsconfig.web.json");
fs.writeFileSync(archivoConfig, JSON.stringify(config, null, 2));
try {
  execSync("npx tsc -p tsconfig.web.json", { cwd: raiz, stdio: "inherit" });
} finally {
  fs.rmSync(archivoConfig, { force: true });
}

// Los navegadores exigen la extensión en los imports relativos.
function recorrer(dir) {
  for (const f of fs.readdirSync(dir)) {
    const p = path.join(dir, f);
    if (fs.statSync(p).isDirectory()) recorrer(p);
    else if (p.endsWith(".js")) {
      const s = fs.readFileSync(p, "utf8").replace(/(from\s+["'])(\.{1,2}\/[^"']+?)(["'])/g, (m, a, b, c) =>
        b.endsWith(".js") ? m : a + b + ".js" + c,
      );
      fs.writeFileSync(p, s);
    }
  }
}
recorrer(salida);
console.log("Núcleo compilado en docs/lib");
