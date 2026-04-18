from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect
from django.contrib.auth import views as auth_views

# Home → redirect to dashboard
def home(request):
    return redirect('/documents/dashboard/')

urlpatterns = [
    path('', home),

    path('admin/', admin.site.urls),

    # documents app
    path('documents/', include('documents.urls')),

    # login system
    path('login/', auth_views.LoginView.as_view(template_name='auth/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]

# media files (file uploads)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)