from django.contrib import admin
from django.urls import path, include, re_path
from django.views.generic import TemplateView
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

urlpatterns = [
    path('admin/', admin.site.urls),
    path('djangoapp/', include('djangoapp.urls')),
    path('', TemplateView.as_view(template_name="Home.html")),
    path('about/', TemplateView.as_view(template_name="About.html")),

    re_path(
        r'^(?:login|register|dealers|dealer/[^/]+|postreview/[^/]+)/?$',
        TemplateView.as_view(template_name="index.html")
    ),
] + staticfiles_urlpatterns()