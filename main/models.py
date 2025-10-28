from django.db import models

class Settings(models.Model):
    name_site = models.CharField("Название сайта", max_length=200)
    description_site = models.TextField("Описание сайта", blank=True)
    logo_site = models.ImageField("Логотип сайта", upload_to="logos/", blank=True, null=True)
    number_site = models.CharField("Номер телефона", max_length=50, blank=True)
    email_site = models.EmailField("Электронная почта", blank=True)
    locate = models.CharField("Адрес (местоположение)", max_length=255, blank=True)

    class Meta:
        verbose_name = "Настройка сайта"
        verbose_name_plural = "Настройки сайта"

    def __str__(self):
        return self.name_site
