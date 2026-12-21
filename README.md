# Spira Equipment Finder

A standalone, browser-based Final Fantasy X equipment research tool.
Searches, zone grouping and reference-scenario probabilities run locally in
the visitor's browser using the packaged equipment data. A Web Worker keeps
calculations off the interface thread.

## Publish on GitHub Pages

1. Create a public GitHub repository named `spira-equipment-finder` using a
   free GitHub account.
2. Upload the **contents** of this folder to the repository root. Keep the
   `data` folder alongside `index.html`. Include `.nojekyll` if your upload
   method supports hidden files.
3. Commit the files to `main`.
4. Open **Settings → Pages**. Under **Build and deployment**, select
   **Deploy from a branch**, then `main` and `/(root)`. Save.
5. Visit the URL shown in Pages settings. It will normally be
   `https://YOUR-USERNAME.github.io/spira-equipment-finder/`.

GitHub Pages is public. Review the game-derived names and equipment data
before publishing. The original game archive, extracted game files and
Python backend are not included.

## Local preview

Serve this folder through any static HTTP server. For example, from its
directory run `python -m http.server 8000` and open
`http://localhost:8000/`. Opening index.html directly as a file may prevent
the browser from loading the worker or data.

## Probability scope

Percentages reproduce the local application's defined 4,096-case reference
scenario. They depend on synthetic aligned RNG histories and do not predict
the RNG state of a particular save. Zone associations do not establish
story-dependent accessibility.

## Credits

Research references include FFXDataParser and FFX-RNG-tracker. Their license
notices are in `licenses/`. Final Fantasy X and its game data belong to
their respective rights holders. This is an unofficial fan research tool.
