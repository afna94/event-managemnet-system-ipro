from django.contrib import admin

from .models import Organizer, EventRequest, EventPayment, EventReview, Program, OrganizerComplaint


admin.site.register(Organizer)
admin.site.register(EventRequest)
admin.site.register(EventReview)
admin.site.register(EventPayment)
admin.site.register(Program)
admin.site.register(OrganizerComplaint)
