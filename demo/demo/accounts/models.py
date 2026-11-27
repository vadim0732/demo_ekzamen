from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.db import models
from django.conf import settings

login_validator = RegexValidator(
    regex=r'^[A-Za-z0-9]{6,}$',
    message='Логин должен содержать только латинские буквы и цифры, минимум 6 символов.'
)

class User(AbstractUser):
    username = models.CharField(
        max_length=150,
        unique=True,
        validators=[login_validator],
        verbose_name='Логин'
    )
    full_name = models.CharField(max_length=150, verbose_name='ФИО')
    birth_date = models.DateField(verbose_name='Дата рождения')
    phone = models.CharField(max_length=20, verbose_name='Телефон')
    email = models.EmailField(verbose_name='E-mail')

    REQUIRED_FIELDS = ['full_name', 'birth_date', 'phone', 'email']

    def __str__(self):
        return self.username

class TransportType(models.Model):
    name = models.CharField(max_length=50, verbose_name='Вид транспорта')
    image = models.ImageField(upload_to='transports/', blank=True, null=True, verbose_name='Изображение')

    def __str__(self):
        return self.name

class Application(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('study', 'Идет обучение'),
        ('done', 'Обучение завершено'),
    ]
    
    PAYMENT_CHOICES = [
        ('card', 'Банковская карта'),
        ('cash', 'Наличные'),
        ('online', 'Онлайн-перевод'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='applications',
        verbose_name='Пользователь'
    )
    transport = models.ForeignKey(
        TransportType, 
        on_delete=models.PROTECT, 
        verbose_name='Транспорт'
    )
    start_date = models.DateField(verbose_name='Дата начала обучения')
    payment_method = models.CharField(
        max_length=10, 
        choices=PAYMENT_CHOICES, 
        verbose_name='Способ оплаты'
    )
    status = models.CharField(
        max_length=10, 
        choices=STATUS_CHOICES, 
        default='new', 
        verbose_name='Статус'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return f'{self.user.username} - {self.transport.name}'

class Review(models.Model):
    application = models.OneToOneField(
        Application, 
        on_delete=models.CASCADE, 
        related_name='review',
        verbose_name='Заявка'
    )
    text = models.TextField(verbose_name='Текст отзыва')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return f'Отзыв к заявке {self.application.id}'