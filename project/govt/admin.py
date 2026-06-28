from django.contrib import admin

from .models import Govt, ProjectRequest, ProjectPayment, ProjectReview, GovtComplaint


admin.site.register(Govt)
admin.site.register(ProjectReview)
admin.site.register(ProjectPayment)
admin.site.register(ProjectRequest)
admin.site.register(GovtComplaint)
