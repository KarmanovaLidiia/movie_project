from django.db import models

class Film(models.Model):
    title = models.CharField('Название фильма', max_length=150)
    description = models.TextField('Описание фильма')
    review = models.TextField('Отзыв')

    class Meta:
        verbose_name = 'фильм'
        verbose_name_plural = 'фильмы'
        ordering = ['-id']  # последние добавленные сверху

    def __str__(self):
        return self.title
