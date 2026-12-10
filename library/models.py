from datetime import timedelta
from django.utils import timezone
from django.db.models import Q
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
# Create your models here.



class Section(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    published_date = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(9999)],
        blank=True,
        null=True
    )
    cover_image = models.ImageField(upload_to='covers/',blank=True, null=True)
    language = models.CharField(max_length=30)
    section_name = models.ForeignKey(Section, on_delete=models.PROTECT)
    shelf_number = models.CharField(max_length=100)

    def __str__(self):
        return self.title

class Loan(models.Model):
    book = models.ForeignKey(Book, on_delete=models.PROTECT)
    borrower_name = models.CharField(max_length=100)
    loan_date = models.DateField(default=timezone.localdate)
    expected_return_date = models.DateField(blank=True, null=True)
    actual_return_date = models.DateField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if self.expected_return_date is None:
            self.expected_return_date = (
                self.loan_date + timedelta(days=14)
            )

        super().save(*args, **kwargs)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["book"],
                condition=Q(actual_return_date__isnull=True),
                name="one_active_loan_per_book"
            )
        ]

    def __str__(self):
        return f"{self.borrower_name} - {self.book.title}"