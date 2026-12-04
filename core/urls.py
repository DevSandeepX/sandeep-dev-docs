from django.contrib import admin
from django.urls import include, path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('documentation/',
         views.documentation,
         name='documentation'),

    path(
        'documentation/<slug:workspace_slug>/<slug:topic_slug>/',
        views.topic_detail,
        name='topic_detail'
    ),
]