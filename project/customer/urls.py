from django.urls import path

from customer import views


app_name = "customer"

urlpatterns = [
    path('', views.index, name="index"),
    path('login/', views.login, name="login"),
    path('logout/', views.logout, name="logout"),
    path('account/', views.account, name="account"),
    path('register/', views.register, name="register"),

    path('events/', views.events, name="events"),
    path('book/<int:id>/', views.book, name="book"),
    path('review/<int:id>/', views.review, name="review"),
    path('review/read/<int:id>/', views.review_read, name="review_read"),

    path('cancels/', views.cancels, name="cancels"),
    path('cancel/<int:id>/', views.cancel, name="cancel"),

    path('complaint/', views.complaint, name="complaint"),

]