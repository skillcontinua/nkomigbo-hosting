# C:\hosting\nkomigbo_hosting\core\urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views_auth, views_sitemap
from . import views as core_views
from django.views.generic import TemplateView, RedirectView
from subjects.views import FourDayWeekOverviewView, FourDayElementOverviewView

urlpatterns = [
    # Favicon and Landing
    path('favicon.ico', RedirectView.as_view(url='/static/favicon.ico', permanent=True)),
    path('', core_views.landing, name='landing'),
    path('home/', core_views.home, name='home'),

    # 🌐 Root Service Worker Route
    path('sw.js', RedirectView.as_view(url='/static/awag/sw.js', permanent=False), name='service_worker'),

    # 🌍 AWAG App
    path('awag/', include('africa_weekly.urls')),

    # 📅 Amuzhi Igbo Calendar App
    path('amuzhi/', include('amuzhi_calendar.urls')),

    # =========================================================================
    # 🎯 MASTER SUBJECTS DELEGATION (Generic Registry, Hubs & Sections)
    # This handles /subjects/, /subjects/<slug>/, /subjects/<slug>/hub/,
    # and /subjects/<slug>/<section>/ cleanly via subjects.urls.
    # =========================================================================

    # Four-Day Week Master Overview & Individual Day Routes
    path('subjects/odinala/four-day-week/', FourDayWeekOverviewView.as_view(), name='four_day_week_overview'),
    path('subjects/odinala/four-day-week/eke/', TemplateView.as_view(template_name="subjects/odinala/four_day_week/eke/eke_overview.html"), name='eke_overview'),
    path('subjects/odinala/four-day-week/orie/', TemplateView.as_view(template_name="subjects/odinala/four_day_week/orie/orie_overview.html"), name='orie_overview'),
    path('subjects/odinala/four-day-week/afo/', TemplateView.as_view(template_name="subjects/odinala/four_day_week/afo/afo_overview.html"), name='afo_overview'),
    path('subjects/odinala/four-day-week/nkwo/', TemplateView.as_view(template_name="subjects/odinala/four_day_week/nkwo/nkwo_overview.html"), name='nkwo_overview'),
    path('subjects/', include(('subjects.urls', 'subjects'), namespace='subjects')),

    # Four-Day Week Master Overview & Individual Day Routes
    path('subjects/odinala/four-day-week/', FourDayWeekOverviewView.as_view(), name='four_day_week_overview'),
    path('subjects/odinala/four-day-week/eke/', FourDayElementOverviewView.as_view(day_slug='eke'), name='eke_overview'),
    path('subjects/odinala/four-day-week/orie/', FourDayElementOverviewView.as_view(day_slug='orie'), name='orie_overview'),
    path('subjects/odinala/four-day-week/afo/', FourDayElementOverviewView.as_view(day_slug='afo'), name='afo_overview'),
    path('subjects/odinala/four-day-week/nkwo/', FourDayElementOverviewView.as_view(day_slug='nkwo'), name='nkwo_overview'),

    # Admin & Authentication
    path('admin/', admin.site.urls),
    path('accounts/signup/', views_auth.signup, name='signup'),
    path('accounts/', include('django.contrib.auth.urls')),

    # Special Pages & Articles (Kept intact for legacy bookmarks/links)
    path('community/metempsychosis-is-only-a-fragment/', TemplateView.as_view(template_name='community/metempsychosis_blog.html'), name='metempsychosis_blog'),
    path('metempsychosis/', TemplateView.as_view(template_name='subjects/esoterism_metempsychosis.html'), name='metempsychosis_short'),
    path('subjects/esoterism/metempsychosis/', TemplateView.as_view(template_name='subjects/esoterism_metempsychosis.html'), name='metempsychosis_main'),
    path('subjects/religion/metempsychosis/', TemplateView.as_view(template_name='subjects/esoterism_metempsychosis.html'), name='metempsychosis_religion'),
    path('subjects/history/riverein-isuama-kinsmen/', TemplateView.as_view(template_name='subjects/riverein_isuama_kinsmen.html'), name='riverein_isuama'),
    path('subjects/history/isuama-resistance/', TemplateView.as_view(template_name='subjects/isuama_resistance.html'), name='isuama_resistance'),
    path('subjects/history/riverein-igbo/', TemplateView.as_view(template_name='subjects/riverein_isuama_kinsmen.html'), name='riverein_history'),
    path('subjects/history/biafra-balkanization/', TemplateView.as_view(template_name='subjects/biafra_balkanization.html'), name='biafra_balkanization'),
    path('subjects/history/de-igbonization/', TemplateView.as_view(template_name='subjects/biafra_balkanization.html'), name='de_igbonization'),
    path('subjects/history/abandoned-property/', TemplateView.as_view(template_name='subjects/abandoned_property.html'), name='abandoned_property'),
    path('subjects/history/igbo-denial-propaganda/', TemplateView.as_view(template_name='subjects/biafra_balkanization.html'), name='igbo_denial'),
    path('subjects/history/mbonu-ojike/', TemplateView.as_view(template_name='subjects/mbonu_ojike.html'), name='mbonu_ojike'),
    path('subjects/history/ogu-nwaka/', TemplateView.as_view(template_name='subjects/ogu_nwaka.html'), name='ogu_nwaka'),
    path('subjects/history/nwangele-ogu-nwaka/', TemplateView.as_view(template_name='subjects/nwangele_ogu_nwaka.html'), name='nwangele_ogu_nwaka'),
    path('subjects/history/isu-ancient-kingdom/', TemplateView.as_view(template_name='subjects/nwangele_ogu_nwaka.html'), name='isu_ancient'),
    path('subjects/history/abajah-history/', TemplateView.as_view(template_name='subjects/nwangele_ogu_nwaka.html'), name='abajah_history'),

    # Other Core Apps & Sitemap
    path('community/', include('community.urls')),
    path('sitemap.xml', views_sitemap.custom_sitemap, name='sitemap_xml'),
    path('robots.txt', TemplateView.as_view(template_name='robots.txt', content_type='text/plain')),
    path('observation/add/', core_views.add_observation, name='observation_add'),
    path('blog/', include('blog.urls')),
    path('podcast/', include('podcast.urls')),
    path('lang1/', include('lang1.urls')),

    # Legacy & Shortcut Redirects
    path(
        'moon_phases/',
        RedirectView.as_view(pattern_name='subjects:moon_phases_overview', permanent=True),
        name='moon_phases_redirect',
    ),
    path('ndebe/', RedirectView.as_view(url='/subjects/language1/', permanent=False)),
    path('odinala/', RedirectView.as_view(url='/subjects/spirituality/', permanent=False)),
    path('lang2/<path:path>/', RedirectView.as_view(url='/subjects/language2/%(path)s/', permanent=False)),
    path('lang2/<path:path>', RedirectView.as_view(url='/subjects/language2/%(path)s/', permanent=False)),
    path('lang2/', RedirectView.as_view(url='/subjects/language2/', permanent=False)),
    path('language2/<path:path>/', RedirectView.as_view(url='/subjects/language2/%(path)s/', permanent=False)),
    path('language2/<path:path>', RedirectView.as_view(url='/subjects/language2/%(path)s/', permanent=False)),
    path('language2/', RedirectView.as_view(url='/subjects/language2/', permanent=False)),
    path('history/', RedirectView.as_view(url='/subjects/history/', permanent=False)),
    path('religion/', RedirectView.as_view(url='/subjects/religion/', permanent=False)),
    path('culture/', RedirectView.as_view(url='/subjects/culture/', permanent=False)),
    path('language1/', RedirectView.as_view(url='/subjects/language1/', permanent=False)),
    path('biafra/', RedirectView.as_view(url='/subjects/history/biafra-balkanization/', permanent=False)),
    path('slavery/', RedirectView.as_view(url='/subjects/history/isuama-resistance/', permanent=False)),
    path('nigeria/', RedirectView.as_view(url='/subjects/nigeria/', permanent=False)),
    path('africa/', RedirectView.as_view(url='/subjects/africa/', permanent=False)),
    path('tradition/', RedirectView.as_view(url='/subjects/tradition/', permanent=False)),
    path('tradition/marriage/', RedirectView.as_view(url='/subjects/tradition/igbo-marriage-overview/', permanent=False)),
    path('tradition/naming/', RedirectView.as_view(url='/subjects/tradition/igbo-naming-overview/', permanent=False)),
    path('esoterism/', RedirectView.as_view(url='/subjects/esoterism/', permanent=False)),
    path('about/', RedirectView.as_view(url='/subjects/about/', permanent=False)),
    path('spirituality/', RedirectView.as_view(url='/subjects/spirituality/', permanent=False)),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)