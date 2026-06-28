from django.contrib import admin

from .models import Provider, EventQuotation, ProjectQuotation, ProviderComplaint

admin.site.register(Provider)
admin.site.register(ProjectQuotation)
admin.site.register(EventQuotation)
admin.site.register(ProviderComplaint)
