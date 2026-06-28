from django.urls import path

from organizer import views


app_name = "organizer"

urlpatterns = [
    path('', views.index, name="index"),
    path('login/', views.login, name="login"),
    path('logout/', views.logout, name="logout"),
    path('account/', views.account, name="account"),
    path('register/', views.register, name="register"),

    path('event/add/', views.event_add, name="event_add"),
    path('quotes/<int:id>/', views.quotes, name="quotes"),
    path('approve/<int:id>/', views.approve, name="approve"),
    path('payment/<int:id>/', views.payment, name="payment"),
    path('paid/<int:id>/', views.paid, name="paid"),
    path('provider/<int:id>/', views.provider_reviews, name="provider_reviews"),

    path('program/add/', views.program_add, name="program_add"),
    path('program/<int:id>/', views.program, name="program"),
    path('reviews/<int:id>/', views.reviews, name="reviews"),
    path('review/<int:id>/', views.review, name="review"),
    path('review/read/<int:id>/', views.review_read, name="review_read"),
    path('refund/<int:id>/', views.refund, name="refund"),

    path('complaint/', views.complaint, name="complaint"),

]