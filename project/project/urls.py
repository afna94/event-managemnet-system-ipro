from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, re_path, path


urlpatterns = [
    path('admin/', admin.site.urls),
    path("manager/", include("manager.urls", namespace="manager")),
    path("", include("customer.urls", namespace="customer")),
    path("provider/", include("provider.urls", namespace="provider")),
    path("organizer/", include("organizer.urls", namespace="organizer")),
    path("govt/", include("govt.urls", namespace="govt")),

]

if settings.DEBUG:
    urlpatterns += (
        static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) +
        static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    )
