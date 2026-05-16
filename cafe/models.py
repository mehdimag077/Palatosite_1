from django.db import models

class CoffeeItem(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Цена")
    image = models.ImageField(upload_to='coffee/', blank=True, null=True, verbose_name="Фото")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Позиция кофе"
        verbose_name_plural = "Меню кофе"

    def __str__(self):
        return self.name

class Dessert(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Цена")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Десерт"
        verbose_name_plural = "Десерты"

    def __str__(self):
        return self.name

class GalleryImage(models.Model):
    image = models.ImageField(upload_to='gallery/', verbose_name="Фото")
    title = models.CharField(max_length=100, blank=True, verbose_name="Название")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    class Meta:
        ordering = ['order']
        verbose_name = "Фото галереи"
        verbose_name_plural = "Галерея"

    def __str__(self):
        return self.title or f"Фото {self.id}"

class Contact(models.Model):
    address = models.CharField(max_length=255, default="г. Шали, ул. Центральная, 10", verbose_name="Адрес")
    phone = models.CharField(max_length=20, default="+7 (928) 123-45-67", verbose_name="Телефон")
    email = models.EmailField(default="info@palato.ru", verbose_name="Email")
    instagram = models.URLField(blank=True, verbose_name="Instagram")
    telegram = models.URLField(blank=True, verbose_name="Telegram")
    work_hours = models.CharField(max_length=100, default="Ежедневно 9:00 - 22:00", verbose_name="Часы работы")

    class Meta:
        verbose_name = "Контакты"
        verbose_name_plural = "Контакты"

    def __str__(self):
        return "Контакты кофейни Palato"