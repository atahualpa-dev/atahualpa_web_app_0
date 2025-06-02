/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",],
  theme: {
    extend: {
      colors: {
        // Fondo principal de la app
        'fondo': '#e5e7eb',           // gris claro
        // Color de títulos y texto principal
        'titulo': '#374151',          // gris oscuro
        'letra-primario': '#374151',  // gris oscuro (igual que 'titulo')
        'letra-secundario':'#6b7280', // gris medio
        // Paleta azul institucional
        'azul-claro': '#0284c7',      // azul claro
        'azul-oscuro': '#0369a1',     // azul oscuro
        // Colores neutros
        'blanco': '#f9fafb',          // blanco casi puro
        'fondo-gris': '#f3f4f6',      // gris muy claro
      }
    },
  },
  plugins: [],
}

