from django.urls import path
from Roleapp.views import Roleview,Roleshow,Roledelete,Roleedit,Roleupdate

urlpatterns = [
    path('',Roleview,name='roleview'),
    path('roleshow',Roleshow,name='roleshow'),
    path('roledelete/<int:Role_id>/',Roledelete,name='roledelete'),
    path('roleedit/<int:Role_id>/',Roleedit,name='roleedit'),
    path('roleupdate/<int:Role_id>/',Roleupdate,name='roleupdate')
]
