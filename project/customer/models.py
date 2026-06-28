from django.db import models

from user.models import User
from organizer.models import Program


class Customer(models.Model):
    name = models.CharField(max_length=255)
    user = models.ForeignKey(User, on_delete=models.CASCADE)


    class Meta:
        db_table = 'customer_customer'
        verbose_name = 'customer'
        verbose_name_plural = 'customers'
        ordering = ('id',)

    def __str__(self):

        return self.name
    

class ProgramTicket(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    organizer = models.ForeignKey("organizer.Organizer", on_delete=models.CASCADE)
    program = models.ForeignKey(Program, on_delete=models.CASCADE)
    qty = models.IntegerField(default=1)
    amount = models.FloatField()
    end_date = models.DateField()
    is_review = models.BooleanField(default=False)
    is_cancel = models.BooleanField(default=False)
    is_refund = models.BooleanField(default=False)


    class Meta:
        db_table = 'customer_ticket'
        verbose_name = 'ticket'
        verbose_name_plural = 'tickets'
        ordering = ('id',)

    def __str__(self):

        return self.program.name
    

class ProgramPayment(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    program = models.ForeignKey(ProgramTicket, on_delete=models.CASCADE)
    organizer = models.ForeignKey("organizer.Organizer", on_delete=models.CASCADE)
    amount = models.FloatField()
    is_paid = models.BooleanField(default=True)
    is_refund = models.BooleanField(default=False)


    class Meta:
        db_table = 'customer_ticket_payment'
        verbose_name = 'ticket payment'
        verbose_name_plural = 'ticket payments'
        ordering = ('id',)

    def __str__(self):

        return self.program.program.name
    


class ProgramReview(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    payment = models.ForeignKey(ProgramPayment, on_delete=models.CASCADE)
    ticket = models.ForeignKey(ProgramTicket, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()


    class Meta:
        db_table = 'customer_ticket_review'
        verbose_name = 'program review'
        verbose_name_plural = 'program reviews'
        ordering = ('id',)

    def __str__(self):

        return self.title
    

class CustomerComplaint(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()


    class Meta:
        db_table = 'customer_complaint'
        verbose_name = 'customer Complaints'
        verbose_name_plural = 'customer Complaintss'
        ordering = ('id',)

    def __str__(self):

        return self.title 