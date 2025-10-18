from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # 🧭 لوحة التحكم
    path('admin/', admin.site.urls),

    # 🏠 روابط التطبيق الأساسي (الصفحات العامة)
    path('', include('core.urls')),  # الصفحة الرئيسية

    # 🛍️ روابط المتجر والمنتجات
    path('products/', include('products.urls')),

    # 💳 روابط الطلبات والسلة والمستخدمين
    path('orders/', include('orders.urls')),
]

# 🖼️ لإظهار الملفات والصور أثناء التطوير
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
