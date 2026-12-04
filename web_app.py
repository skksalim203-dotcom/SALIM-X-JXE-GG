import os
from aiohttp import web

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES = os.path.join(BASE_DIR, "templates")
ASSETS = os.path.join(BASE_DIR, "assets")

async def page(request):
    filename = request.match_info["filename"]
    allowed = {"index.html", "login.html", "dashboard.html", "admin.html"}
    if filename not in allowed:
        raise web.HTTPNotFound()
    return web.FileResponse(os.path.join(TEMPLATES, filename))

async def root(request):
    return web.FileResponse(os.path.join(TEMPLATES, "index.html"))

async def login(request):
    return web.FileResponse(os.path.join(TEMPLATES, "login.html"))

async def dashboard(request):
    return web.FileResponse(os.path.join(TEMPLATES, "dashboard.html"))

async def admin(request):
    return web.FileResponse(os.path.join(TEMPLATES, "admin.html"))

async def api_disabled(request):
    return web.json_response(
        {"ok": False, "error": "This web-only deployment does not include the original automation/API backend."},
        status=501
    )

app = web.Application()
app.router.add_get("/", root)
app.router.add_get("/index", root)
app.router.add_get("/login", login)
app.router.add_get("/dashboard", dashboard)
app.router.add_get("/admin-panel", admin)
app.router.add_get("/admin-panel/", admin)
app.router.add_get("/templates/{filename}", page)
app.router.add_static("/assets/", ASSETS, show_index=False)

# Keep unsupported backend calls explicit instead of silently pretending to work.
app.router.add_route("*", "/api/{tail:.*}", api_disabled)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))
    web.run_app(app, host="0.0.0.0", port=port)
