from django.db import models

from user.models import User
from organizer.models import EventRequest
from govt.models import ProjectRequest


class Provider(models.Model):
    name = models.CharField(max_length=255)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    file = models.FileField(upload_to="file")


    class Meta:
        db_table = 'provider_provider'
        verbose_name = 'provider'
        verbose_name_plural = 'providers'
        ordering = ('id',)

    def __str__(self):

        return self.name
    

class EventQuotation(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    quote = models.FileField(upload_to="quotes")
    provider = models.ForeignKey(Provider, on_delete=models.CASCADE)
    event = models.ForeignKey(EventRequest, on_delete=models.CASCADE)
    is_approved = models.BooleanField(default=False)
    is_paid = models.BooleanField(default=False)
    is_reviewed = models.BooleanField(default=False)


    class Meta:
        db_table = 'provider_quotation'
        verbose_name = 'quotation'
        verbose_name_plural = 'quotations'
        ordering = ('id',)

    def __str__(self):

        return self.title
    

class ProjectQuotation(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    quote = models.FileField(upload_to="quotes")
    provider = models.ForeignKey(Provider, on_delete=models.CASCADE)
    project = models.ForeignKey(ProjectRequest, on_delete=models.CASCADE)
    is_approved = models.BooleanField(default=False)
    is_paid = models.BooleanField(default=False)
    is_reviewed = models.BooleanField(default=False)


    class Meta:
        db_table = 'provider_project_quotation'
        verbose_name = 'project quotation'
        verbose_name_plural = 'project quotations'
        ordering = ('id',)

    def __str__(self):

        return self.title
    


class ProviderComplaint(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    provider = models.ForeignKey(Provider, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()


    class Meta:
        db_table = 'provider_complaint'
        verbose_name = 'provider Complaints'
        verbose_name_plural = 'provider Complaintss'
        ordering = ('id',)

    def __str__(self):

        return self.title 