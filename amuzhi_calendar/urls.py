from django.urls import path
from . import views
app_name = 'amuzhi_calendar'
urlpatterns = [
    path('', views.calendar_view, name='index'),
    path('today/', views.today_view, name='today'),
    path('calculator/', views.market_calculator_view, name='calculator'),
    path('quiz/', views.quiz_view, name='quiz'),
    path('festival/', views.festival_view, name='festival'),
    path('certificate/', views.certificate_generator_view, name='certificate'),
    path('certificate/verify-payment/', views.certificate_verify_payment_view, name='certificate_verify_payment'),
    path('certificate/<str:cert_id>/', views.certificate_detail_view, name='certificate_detail'),
    path('<int:year>/', views.year_view, name='year'),
    path('<int:year>/<int:month>/', views.month_view, name='month'),
    path('convert/<int:day>/<int:month>/<int:year>/', views.convert_view, name='convert'),
]
