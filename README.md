# Asyncapp website

The website for Asyncapp projects: AppDrop, WiFi Mirror and RECedit. Built with Astro and Tailwind CSS.

```sh
npm ci
npm run dev      # http://localhost:4321
npm run build    # static site in dist/
```

Project names, links and descriptions are in `src/site.js`. Each build refreshes the YouTube list in `src/data/videos.json` (needs Python 3) and keeps the saved copy if the feed is unavailable.

## Deploy

Every push to `main` publishes `dist/` to GitHub Pages, and a daily run refreshes the videos. The workflow reads the address from the repository Pages settings, so run it again after changing the custom domain.
