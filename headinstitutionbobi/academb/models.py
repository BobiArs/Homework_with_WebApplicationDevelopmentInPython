from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
# MinValueValidator - перевіряє, щоб введене число було не меншим за вказаний мінімум, тобто 1

class Department(models.Model):
    name = models.CharField(max_length = 150, unique = True, verbose_name = "Назва кафедри")
    description = models.TextField(blank = True, verbose_name = "Опис")
    building = models.CharField(max_length = 50, verbose_name = "Корпус університету")

    class Meta:
        verbose_name = "Кафедра"
        verbose_name_plural = "Кафедри"

    def __str__(self):
        return f"{self.name} (Корпус: {self.building})"

class Teacher(models.Model):
    first_name = models.CharField(max_length = 100, verbose_name = "Ім'я")
    last_name = models.CharField(max_length = 100, verbose_name = "Прізвище")
    email = models.EmailField(unique = True, verbose_name = "Електронна пошта")
    specialization = models.CharField(max_length = 200, verbose_name = "Спеціалізація")
    experience = models.PositiveIntegerField(
        default = 0,
        validators = [MinValueValidator(0)],
        verbose_name = "Досвід (років)"
    )

    department = models.ForeignKey(
        Department,
        on_delete = models.SET_NULL,
        null = True,
        blank = True,
        related_name = "teachers",
        verbose_name = "Кафедра"
    )

    class Meta:
        verbose_name = "Викладач"
        verbose_name_plural = "Викладачі"

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.specialization})"

class Course(models.Model):
    name = models.CharField(max_length = 200, verbose_name = "Назва курсу")
    description = models.TextField(blank = True, verbose_name = "Опис")
    credits = models.PositiveIntegerField(
        validators = [MinValueValidator(1)],
        verbose_name = "Кількість кредитів"
    )

    teacher = models.ForeignKey(
        Teacher,
        on_delete = models.SET_NULL,
        null = True,
        blank = True,
        related_name = "courses",
        verbose_name = "Викладач"
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name = "courses",
        verbose_name = "Кафедра"
    )

    def __str__(self):
        return f"{self.name} ({self.credits} кр.)"

class Student(models.Model):
    first_name = models.CharField(max_length = 100, verbose_name = "Ім'я")
    last_name = models.CharField(max_length = 100, verbose_name = "Прізвище")
    email = models.EmailField(unique = True, verbose_name = "Електронна пошта")
    date_of_birth = models.DateField(verbose_name = "Дата народження")
    enrollment_date = models.DateField(verbose_name = "Дата вступу")

    courses = models.ManyToManyField(
        Course,
        through = 'Enrollment',
        related_name = 'students',
        verbose_name = "Курси"
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Enrollment(models.Model):
    class Status(models.TextChoices):
        IN_PROGRESS = 'In Progress', 'In Progress'
        COMPLETED = 'Completed', 'Completed'
        FAILED = 'Failed', 'Failed'

    student = models.ForeignKey(
        Student,
        on_delete = models.CASCADE,
        related_name = "enrollments",
        verbose_name = "Студент"
    )
    course = models.ForeignKey(
        Course,
        on_delete = models.CASCADE,
        related_name = "enrollments",
        verbose_name = "Курс"
    )
    enrollment_date = models.DateField(auto_now_add = True, verbose_name = "Дата запису")
    grade = models.DecimalField(
        max_digits = 5,
        decimal_places = 2,
        null = True,
        blank = True,
        validators = [MinValueValidator(0), MaxValueValidator(100)],
        verbose_name = "Оцінка"
    )
    status = models.CharField(
        max_length = 20,
        choices = Status.choices,
        default = Status.IN_PROGRESS,
        verbose_name = "Статус"
    )

    class Meta:
        unique_together = ('student', 'course')

    def __str__(self):
        return f"{self.student} -> {self.course} [{self.status}]"