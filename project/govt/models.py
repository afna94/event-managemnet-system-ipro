from django.db import models

from user.models import User


class Govt(models.Model):
    name = models.CharField(max_length=255)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    file = models.FileField(upload_to="file")


    class Meta:
        db_table = 'govt_govt'
        verbose_name = 'govt'
        verbose_name_plural = 'govts'
        ordering = ('id',)

    def __str__(self):

        return self.name
    


class ProjectRequest(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    title = models.CharField(max_length=255)
    govt = models.ForeignKey(Govt, on_delete=models.CASCADE)
    description = models.TextField()
    quote = models.FileField(upload_to="quotes")
    end_date = models.DateField()


    class Meta:
        db_table = 'govt_project'
        verbose_name = 'project'
        verbose_name_plural = 'projects'
        ordering = ('id',)

    def __str__(self):

        return self.title
    

class ProjectPayment(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    govt = models.ForeignKey(Govt, on_delete=models.CASCADE)
    provider = models.ForeignKey("provider.Provider", on_delete=models.CASCADE)
    project = models.ForeignKey(ProjectRequest, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)


    class Meta:
        db_table = 'govt_project_payment'
        verbose_name = 'project payment'
        verbose_name_plural = 'project payments'
        ordering = ('id',)

    def __str__(self):

        return self.project.title
    


class ProjectReview(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    project = models.ForeignKey("provider.ProjectQuotation", on_delete=models.CASCADE)
    provider = models.ForeignKey("provider.Provider", on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    govt = models.ForeignKey(Govt, on_delete=models.CASCADE)


    class Meta:
        db_table = 'govt_project_review'
        verbose_name = 'project review'
        verbose_name_plural = 'project reviews'
        ordering = ('id',)

    def __str__(self):

        return self.title
    

class GovtComplaint(models.Model):
    created_datetime = models.DateTimeField(auto_now=True)
    govt = models.ForeignKey(Govt, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()


    class Meta:
        db_table = 'govt_complaint'
        verbose_name = 'govt Complaints'
        verbose_name_plural = 'govt Complaintss'
        ordering = ('id',)

    def __str__(self):

        return self.title 