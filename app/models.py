from django.db import models
import datetime


class TimestampMixin(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True, editable=False)

    class Meta:
        abstract = True


class Hospital(TimestampMixin):
    name = models.CharField(max_length=100, verbose_name="Название поликлиники")
    address = models.CharField(max_length=255, verbose_name="Адрес")

    class Meta:
        ordering = ("-created_at", "name")
        verbose_name = "Поликлиника"
        verbose_name_plural = "Поликлиники"
        db_table = "hospitals"

    def __str__(self):
        return self.name

class Service(TimestampMixin):
    name = models.CharField(max_length=20, verbose_name="Название услуги")
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00,
                                verbose_name="Стоимость услуги (руб)")

    class Meta:
        ordering = ('-created_at',)
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"
        db_table = "service"

    def __str__(self):
        return f'{self.surname} {self.name} {self.patronymic}'


class Doctor(TimestampMixin):
    name = models.CharField(max_length=20, verbose_name="Имя")
    surname = models.CharField(max_length=20, verbose_name="Фамилия")
    patronymic = models.CharField(max_length=20, verbose_name="Отчество", blank=True)
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE, related_name='doctors')
    start_time = models.TimeField(default=datetime.time(8, 0),verbose_name="Начало рабочего дня")
    end_time = models.TimeField( default=datetime.time(18, 0),verbose_name="Конец рабочего дня")

    services = models.ManyToManyField(Service, related_name='doctors', blank=True)

    class Meta:
        ordering = ('-created_at',)
        verbose_name = "Врач"
        verbose_name_plural = "Врачи"
        db_table = "doctor"

    def __str__(self):
        return f'{self.surname} {self.name} {self.patronymic}'