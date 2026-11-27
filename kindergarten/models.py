from django.db import models

class Group(models.Model):
    name = models.CharField(max_length=50, verbose_name="Название группы")
    age_range = models.CharField(max_length=20, verbose_name="Возрастной диапазон")
    teacher_name = models.CharField(max_length=100, verbose_name="Воспитатель")
    capacity = models.PositiveIntegerField(default=15, verbose_name="Вместимость")

    def __str__(self):
        return self.name

class Child(models.Model):
    group = models.ForeignKey(
        Group, on_delete=models.CASCADE,
        related_name='children', verbose_name="Группа"
    )
    first_name = models.CharField(max_length=50, verbose_name="Имя")
    last_name = models.CharField(max_length=50, verbose_name="Фамилия")
    birth_date = models.DateField(verbose_name="Дата рождения")
    parent_phone = models.CharField(max_length=20, verbose_name="Телефон родителя")
    enrolled_at = models.DateField(auto_now_add=True, verbose_name="Дата зачисления")

    def __str__(self):
        return f"{self.last_name} {self.first_name}"

class Attendance(models.Model):
    child = models.ForeignKey(
        Child, on_delete=models.CASCADE,
        related_name='attendances', verbose_name="Ребёнок"
    )
    date = models.DateField(verbose_name="Дата")
    is_present = models.BooleanField(default=True, verbose_name="Присутствует")
    note = models.TextField(blank=True, verbose_name="Примечание")

    class Meta:
        unique_together = ('child', 'date')

    def __str__(self):
        return f"{self.child} — {self.date}"