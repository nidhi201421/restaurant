from django.contrib import admin
from .models import Home, About, Menu, Contact, Customuser, Logo

# Register your models here.

admin.site.register(Home)
admin.site.register(About)
admin.site.register(Menu)
admin.site.register(Contact)
admin.site.register(Customuser)
admin.site.register(Logo)

