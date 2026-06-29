from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Book(models.Model):
    title = models.CharField('Название', max_length=200)
    author = models.CharField('Автор', max_length=200)
    year = models.PositiveIntegerField(
        'Год издания',
        validators=[MinValueValidator(1), MaxValueValidator(2026)],
    )
    genre = models.CharField('Жанр', max_length=100)
    description = models.TextField('Описание', blank=True)
    price = models.DecimalField('Цена', max_digits=8, decimal_places=2)
    in_stock = models.BooleanField('В наличии', default=True)
    cover = models.URLField('Ссылка на обложку', blank=True)
    created_at = models.DateTimeField('Добавлено', auto_now_add=True)

    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
        ordering = ['title']

    def __str__(self):
        return self.title
