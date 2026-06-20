from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название категории")

    def init(self, args, **kwargs):
        super().init(args, **kwargs)
        self.id = None

    def str(self):
        return self.name

class Tag(models.Model):
    name = models.CharField(max_length=50, verbose_name="Тег")

    def str(self):
        return self.name

class Task(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('in_progress', 'В процессе'),
        ('completed', 'Завершена'),
    ]

    title = models.CharField(max_length=100, verbose_name="Заголовок")
    description = models.TextField(verbose_name="Описание", blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks')

    tags = models.ManyToManyField(Tag, blank=True, related_name='tasks')

    def str(self):
        return self.title

# Create your models here.

