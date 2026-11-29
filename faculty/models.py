from django.db import models


class HomePage(models.Model):
    title = models.CharField('Назва факультету', max_length=200)
    about = models.TextField('Опис')
    address = models.CharField('Адреса', max_length=300)
    phone = models.CharField('Телефон', max_length=100)
    email = models.EmailField('Email')

    class Meta:
        verbose_name = 'Головна сторінка'
        verbose_name_plural = 'Головна сторінка'

    def __str__(self):
        return self.title


class Department(models.Model):
    name = models.CharField('Назва', max_length=200)
    head = models.CharField('Завідувач кафедри', max_length=200)

    class Meta:
        verbose_name = 'Кафедра'
        verbose_name_plural = 'Кафедри'

    def __str__(self):
        return self.name


class Program(models.Model):
    name = models.CharField('Назва', max_length=200)
    code = models.CharField('Код', max_length=20)
    description = models.TextField('Опис')
    coordinator_name = models.CharField('Координатор набору', max_length=200)
    coordinator_contact = models.CharField('Контакт координатора', max_length=200)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='programs', verbose_name='Випускова кафедра')
    disciplines = models.TextField('Дисципліни (кожна з нового рядка)', blank=True)

    class Meta:
        verbose_name = 'Спеціальність'
        verbose_name_plural = 'Спеціальності'

    def __str__(self):
        return self.name

    def discipline_list(self):
        return [d.strip() for d in self.disciplines.splitlines() if d.strip()]


class Teacher(models.Model):
    name = models.CharField('Імʼя', max_length=200)
    position = models.CharField('Посада', max_length=200)
    degree = models.CharField('Науковий ступінь', max_length=200)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='teachers', verbose_name='Кафедра')

    class Meta:
        verbose_name = 'Викладач'
        verbose_name_plural = 'Викладачі'

    def __str__(self):
        return self.name
