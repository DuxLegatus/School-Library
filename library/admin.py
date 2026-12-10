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
class LoanStatusFilter(admin.SimpleListFilter):
    title = "Loan status"
    parameter_name = "status"

    def lookups(self, request, model_admin):
        return [
            ("active", "Active loans"),
            ("returned", "Returned loans"),
            ("all", "All loans"),
        ]

    def queryset(self, request, queryset):
        if self.value() == "active":
            return queryset.filter(actual_return_date__isnull=True)

        if self.value() == "returned":
            return queryset.filter(actual_return_date__isnull=False)

        if self.value() == "all":
            return queryset

class LoanStatusFilter(admin.SimpleListFilter):
    title = "Loan status"
    parameter_name = "status"

    def lookups(self, request, model_admin):
        return [
            ("active", "Active loans"),
            ("returned", "Returned loans"),
            ("all", "All loans"),
        ]

    def queryset(self, request, queryset):
        if self.value() == "active":
            return queryset.filter(actual_return_date__isnull=True)

        if self.value() == "returned":
            return queryset.filter(actual_return_date__isnull=False)

        if self.value() == "all":
            return queryset

        return None


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = (
        "book",
        "borrower_name",
        "loan_date",
        "expected_return_date",
        "actual_return_date",
    )

    search_fields = ("book__title", "borrower_name")

    list_filter = (
        LoanStatusFilter,
        "loan_date",
        "expected_return_date",
    )

    ordering = ("-loan_date",)

    def get_queryset(self, request):
        queryset = super().get_queryset(request)

        if "status" not in request.GET:
            return queryset.filter(actual_return_date__isnull=True)

        return queryset
