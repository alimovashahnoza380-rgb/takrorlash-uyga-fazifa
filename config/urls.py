from django.contrib import admin
from django.urls import path
from dastur.views import dastur_view
from dars.views import dars_view
from telfon.views import telefon_view, delete_telefon
from talabalar.views import talaba_view, delete_talaba
from guruhlar.views import gurux_view, delete_gurux
from kitob.views import kitob_view, delete_kitob
from maxsulot.views import maxsulot_view, delete_maxsulot

urlpatterns = [
    path('admin/', admin.site.urls),
    path('dastur/', dastur_view, name='dastur_list'),
    path('dars/', dars_view, name='dars_list'),
    path('telfon/', telefon_view, name='telefon_list'),
    path('telfon/delete/<int:pk>/', delete_telefon, name='delete_telefon'),
    path('talabalar/', talaba_view, name='talaba_list'),
    path('talabalar/delete/<int:pk>/', delete_talaba, name='delete_talaba'),
    path('guruhlar/', gurux_view, name='gurux_list'),
    path('guruhlar/delete/<int:pk>/', delete_gurux, name='delete_gurux'),
    path('kitob/', kitob_view, name='kitob_list'),
    path('kitob/delete/<int:pk>/', delete_kitob, name='delete_kitob'),
    path('maxsulot/', maxsulot_view, name='maxsulot_list'),
    path('maxsulot/delete/<int:pk>/', delete_maxsulot, name='delete_maxsulot'),
]