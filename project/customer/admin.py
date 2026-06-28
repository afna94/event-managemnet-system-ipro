from django.contrib import admin

from .models import Customer, ProgramTicket, ProgramPayment, ProgramReview, CustomerComplaint


admin.site.register(Customer)
admin.site.register(ProgramTicket)
admin.site.register(ProgramReview)
admin.site.register(ProgramPayment)
admin.site.register(CustomerComplaint)