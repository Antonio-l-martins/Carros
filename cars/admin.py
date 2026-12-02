from django.contrib import admin # importação de modulos
from cars.models import Car, Brand      # importação de modulos

class BrandAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


# Register your models here. # aqui eu vou registra os carros
class CarAdmin(admin.ModelAdmin):
    list_display = ('model', 'brand', 'factory_year', 'models_year', 'value')
    search_fields = ('model', 'brand')


admin.site.register(Brand, BrandAdmin)
admin.site.register(Car, CarAdmin)
