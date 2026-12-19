# from . import views
# from django.urls import path

# urlpatterns = [
#     path('',views.myindex,name='index'),
#     # path('submitquery',views.submitquery,name='submitquery'),
#     path('process_frame',views.process_frame,name='process_frame'),
# ]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('process_frame', views.process_frame, name='process_frame'),# type: ignore
    path('final', views.final, name='final'), 
]
