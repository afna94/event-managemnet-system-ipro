from django.db import models

from user.models import User

class Organizer(models.Model):
    name = models.CharField(max_length=255)
    user = models.ForeignKey(User, on_delete=models.CASCADE)


    class Meta:
        db_table = 'organizer_organizer'
        verbose_name = 'organizer'
        verbose_name_plural = 'organizers'
        ordering = ('id',)

    def __str__(self):

        return self.name
    

class EventRequest(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    name = models.CharField(max_length=255)
    organizer = models.ForeignKey(Organizer, on_delete=models.CASCADE)
    description = models.TextField()
    budget = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    end_date = models.DateField()


    class Meta:
        db_table = 'organizer_event'
        verbose_name = 'event'
        verbose_name_plural = 'events'
        ordering = ('id',)

    def __str__(self):

        return self.name
    

class EventPayment(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    organizer = models.ForeignKey(Organizer, on_delete=models.CASCADE)
    provider = models.ForeignKey("provider.Provider", on_delete=models.CASCADE)
    event = models.ForeignKey(EventRequest, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)


    class Meta:
        db_table = 'organizer_payment'
        verbose_name = 'payment'
        verbose_name_plural = 'payments'
        ordering = ('id',)

    def __str__(self):

        return self.event.name
    


class EventReview(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    event = models.ForeignKey("provider.EventQuotation", on_delete=models.CASCADE)
    organizer = models.ForeignKey(Organizer, on_delete=models.CASCADE)
    provider = models.ForeignKey("provider.Provider", on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()

    class Meta:
        db_table = 'organizer_review'
        verbose_name = 'review'
        verbose_name_plural = 'reviews'
        ordering = ('id',)

    def __str__(self):

        return self.title
    

class Program(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    organizer = models.ForeignKey(Organizer, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to="programs")
    description = models.TextField()
    location = models.CharField(max_length=255)
    price = models.FloatField()
    end_date = models.DateField()
    program_date = models.DateField()
    program_time = models.TimeField()
    qty = models.IntegerField()
    file = models.FileField(upload_to="file")
    is_active = models.BooleanField(default=False)
    

    class Meta:
        db_table = 'organizer_program'
        verbose_name = 'program'
        verbose_name_plural = 'programs'
        ordering = ('id',)

    def __str__(self):

        return self.name
    


class OrganizerComplaint(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    organizer = models.ForeignKey(Organizer, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()


    class Meta:
        db_table = 'organizer_complaint'
        verbose_name = 'organizer Complaints'
        verbose_name_plural = 'organizer Complaintss'
        ordering = ('id',)

    def __str__(self):

        return self.title 