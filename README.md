# Panhandle Plumbing and Pools

Static website (plain HTML/CSS, no framework). Deploys to Vercel with no build step.

## Before you launch
1. Open `build.js` and set `SITE` to your real domain (canonical tags and sitemap use it).
2. Edit copy (About, reviews, services text, privacy policy) in `src/data.js`.
3. Run `node build.js` to regenerate every page, `sitemap.xml`, and `robots.txt`, then commit.

The contact form already sends through Formspree (form ID is set in `build.js`).

## Deploy
Push to GitHub, then in Vercel choose "Add New Project", import the repo, leave Framework Preset as "Other" and the build command empty. Add your domain under Project Settings > Domains.
