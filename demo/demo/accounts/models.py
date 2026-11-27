from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.db import models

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
    phone = models.CharField(max_length=20, verbose_name='Контактный телефон')
    email = models.EmailField(verbose_name='E-mail')

    REQUIRED_FIELDS = ['full_name', 'birth_date', 'phone', 'email']