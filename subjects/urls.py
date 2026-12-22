# C:\hosting\nkomigbo_hosting\subjects\urls.py
from django.urls import path
from . import views

app_name = 'subjects'

urlpatterns = [
    path('monographs/', views.monograph_store_view, name='monograph_store'),
    path('monographs/verify-payment/', views.monograph_verify_payment_view, name='monograph_verify_payment'),
    path('monographs/<str:order_id>/', views.monograph_reader_view, name='monograph_reader'),
    path(
        'odinala/four-day-week/<slug:day>/monographs/<slug:topic>/',
        views.four_day_monograph_detail,
        name='four_day_monograph_detail',
    ),
    path(
        'odinala/moon-phases/',
        views.moon_phases_overview,
        name='moon_phases_overview',
    ),
    path('', views.subject_list, name='list'),  # /subjects/ - 21 subjects, 121 pages
    path('<slug:subject_slug>/', 
        views.subject_detail, 
        name='detail'
    ),  # /subjects/history/
    path('<slug:subject_slug>/<slug:page_slug>/', 
        views.page_detail, 
        name='page'
    ),  # /subjects/history/history-intro/
    path(
        'odinala/moon-phases/',
        views.moon_phases_overview,
        name='moon_phases_overview',
    ),
    path(
        'odinala/moon-phases/significance/',
        views.moon_phases_significance,
        name='moon_phases_significance',
    ),
    path(
        'odinala/moon-phases/vocations/',
        views.moon_phases_vocations,
        name='moon_phases_vocations',
    ),
]