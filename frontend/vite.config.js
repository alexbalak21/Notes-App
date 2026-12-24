import { defineConfig, loadEnv } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig(({ mode }) => ({
  // URL prefix of the app, set by VITE_BASE_PATH (see .env.production)
  base: loadEnv(mode, process.cwd()).VITE_BASE_PATH || "/",
  plugins: [react()],
  server: {
    proxy: {
      "/api": {
        target: "http://localhost:5000",
        changeOrigin: true,
        secure: false,
      },
    },
  },
   build: {
    outDir: "../backend/templates",
    emptyOutDir: true,
    rollupOptions: {
      output: {
        // Libraries get their own files, so browsers keep them cached between releases
        manualChunks(id) {
          if (/node_modules[\\/](react|react-dom|react-router|scheduler)[\\/]/.test(id)) return "react";
        },
      },
    },
  },
}))