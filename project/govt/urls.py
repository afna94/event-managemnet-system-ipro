from django.urls import path

from govt import views


app_name = "govt"

urlpatterns = [
    path('', views.index, name="index"),
    path('login/', views.login, name="login"),
    path('logout/', views.logout, name="logout"),
    path('account/', views.account, name="account"),
    path('register/', views.register, name="register"),

    path('project/request/', views.project_req, name="project_req"),
    path('quotes/<int:id>/', views.quotes, name="quotes"),
    path('approve/<int:id>/', views.approve, name="approve"),
    path('payment/<int:id>/', views.payment, name="payment"),
    path('paid/<int:id>/', views.paid, name="paid"),
    path('review/<int:id>/', views.review, name="review"),
    path('review/read/<int:id>/', views.review_read, name="review_read"),
    path('provider/<int:id>/', views.provider_reviews, name="provider_reviews"),

    path('complaint/', views.complaint, name="complaint"),


]