from django.urls import path

from provider import views


app_name = "provider"

urlpatterns = [
    path('', views.index, name="index"),
    path('login/', views.login, name="login"),
    path('logout/', views.logout, name="logout"),
    path('account/', views.account, name="account"),
    path('register/', views.register, name="register"),

    path('project/<int:id>/', views.project, name="project"),
    path('event/<int:id>/', views.event, name="event"),
    path('myqoute/', views.myqoute, name="myqoute"),
    path('project/review/<int:id>/', views.p_review, name="p_review"),
    path('event/review/<int:id>/', views.e_review, name="e_review"),

    path('complaint/', views.complaint, name="complaint"),


]