import {defineConfig} from 'astro/config';
import tailwind from '@tailwindcss/vite';
// The Pages workflow sets both, so the site works under /asyncapps_webpage and on a custom domain.
export default defineConfig({output:'static',site:process.env.SITE_ORIGIN||'https://www.asyncapps.com',base:process.env.BASE_PATH||'/',vite:{plugins:[tailwind()]}});
