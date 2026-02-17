from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),

    #Pagina principal home index
    path('', index, name="index"),
    path('/login', login_v, name="login"),
    path('/panel', panel, name="panel"),
    path('/logout', logout_v, name="logout"),

    path('panel/proyecto/nuevo/', crear_proyecto, name='crear_proyecto'),
    path('panel/proyecto/editar/<int:id>/', editar_proyecto, name='editar_proyecto'),
    path('panel/proyecto/eliminar/<int:id>/', eliminar_proyecto, name='eliminar_proyecto')



] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
