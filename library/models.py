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
    loan_date = models.DateField(auto_now_add=True)
    expected_return_date = models.DateField()
    actual_return_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.borrower_name} - {self.book.title}"