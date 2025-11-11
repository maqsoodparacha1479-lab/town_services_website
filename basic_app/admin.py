from django.contrib import admin
from .models import UserProfile, ServiceRequest

admin.site.register(UserProfile)
admin.site.register(ServiceRequest)
# core/admin.py
from django.contrib import admin
from .models import ServiceProvider

admin.site.register(ServiceProvider)



from django.contrib import admin
from .models import Feedback

admin.site.register(Feedback)




