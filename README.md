# JXE — Render Web-only package

This package keeps the four original HTML templates and the original guild emblem from `v3.zip`, and adds a minimal Render-compatible web server.

## Deploy to Render

1. Extract this ZIP.
2. Upload the extracted files to a GitHub repository.
3. In Render, choose **New + → Blueprint** and connect the repository.
4. Render reads `render.yaml`; the service starts with `python web_app.py`.

## Included

- `templates/index.html`
- `templates/login.html`
- `templates/dashboard.html`
- `templates/admin.html`
- `assets/guild-emblem.png`
- `web_app.py`, `requirements.txt`, `render.yaml`, `Procfile`, `runtime.txt`, `.gitignore`

## Important limitation

This is a **web-only UI deployment**, not the complete original application. The original `app.py` also starts game/account automation and depends on its backend modules and data files. Those automation components are intentionally not included or started here.

The HTML pages are served, but their original dynamic API actions (authentication, account controls, team operations, admin actions, etc.) will not work because the original backend is not part of this web-only package. API requests return HTTP 501 rather than pretending to succeed.

To make those features work, they would need a separately reviewed, safe backend implementation.
