import mimetypes
from pathlib import Path

from django.conf import settings
from django.contrib import admin
from django.http import FileResponse, Http404, HttpResponseRedirect
from django.urls import include, path, re_path
from django.views.generic import RedirectView

admin.site.site_header = "Jessna Event"
admin.site.site_title = "Jessna Event"


def rediriger_invitation(request, code):
    """Les invitations sont affichées par Next.js, pas par Django."""
    return HttpResponseRedirect(f"{settings.FRONTEND_URL.rstrip('/')}/i/{code}")


def servir_image_media(request, chemin):
    """Sert les images publiques enregistrées sur le disque persistant Altare."""
    racine = Path(settings.MEDIA_ROOT).resolve()
    fichier = (racine / chemin).resolve()
    try:
        fichier.relative_to(racine)
    except ValueError as exc:
        raise Http404 from exc

    type_mime, _ = mimetypes.guess_type(fichier.name)
    if not fichier.is_file() or not type_mime or not type_mime.startswith("image/"):
        raise Http404

    reponse = FileResponse(fichier.open("rb"), content_type=type_mime)
    reponse["X-Content-Type-Options"] = "nosniff"
    reponse["Cache-Control"] = "public, max-age=3600"
    return reponse


urlpatterns = [
    path("django-admin/", admin.site.urls),
    # Alias pratique : /admin/ redirige vers l'interface Django officielle.
    path("admin/", RedirectView.as_view(url="/django-admin/", permanent=False)),
    path("i/<str:code>/", rediriger_invitation),
    path("i/<str:code>", rediriger_invitation),
    path("api/", include("invitations.urls")),
]

# Route média indépendante de DEBUG ; seuls les fichiers image sous MEDIA_ROOT
# sont accessibles, avec protection contre les chemins qui sortent du dossier.
urlpatterns += [re_path(r"^media/(?P<chemin>.+)$", servir_image_media)]
