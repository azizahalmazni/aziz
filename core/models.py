from django.db import models

class Page(models.Model):
    title = models.CharField(max_length=200, verbose_name="العنوان")
    content = models.TextField(verbose_name="المحتوى")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "صفحة"
        verbose_name_plural = "الصفحات"

    def __str__(self):
        return self.title
