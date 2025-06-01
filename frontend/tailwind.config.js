/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",],
  theme: {
    extend: {
      colors: {
        'fondo': '#e5e7eb',
        'titulo': '#374151',
        'letra-primario': '#374151',
        'letra-secundario':'#6b7280',
        'azul-claro': '#0284c7',
        'azul-oscuro': '#0369a1',
        'blanco': '#f9fafb',
        'fondo-gris': '#f3f4f6',
      }
    },
  },
  plugins: [],
}

