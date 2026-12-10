from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    # 活動ページ（funITclub/claude-plugins の wg-activity）。紹介・チケットの一覧。
    # 本番では /benkyokai/activity/ に付く（homepage の wg-apps.yml で決める）。
    path('activity/', include('benkyokai_activity.urls', namespace='benkyokai_activity')),

    path('', include('core.urls', namespace='core')),
]
