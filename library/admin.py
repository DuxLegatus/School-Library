from django.contrib import admin
from .models import Section, Book, Loan

# Register your models here.
@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'published_date', 'language', 'section_name', 'shelf_number')
    search_fields = ('title', 'author')
    list_filter = ('section_name',)

@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ('id', 'book', 'borrower_name', 'loan_date', 'expected_return_date', 'actual_return_date')
    search_fields = ('borrower_name',)
    list_filter = ('loan_date', 'expected_return_date', 'actual_return_date')