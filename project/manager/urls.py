from django.urls import path

from manager import views


app_name = "manager"

urlpatterns = [
    path('', views.index, name="index"),
    path('login/', views.login, name="login"),
    path('logout/', views.logout, name="logout"),
    path('account/', views.account, name="account"),

    path('govts/', views.govts, name="govts"),
    path('govts/approve/<int:id>/', views.govts_appr, name="govts_appr"),
    path('organizers/', views.organizers, name="organizers"),
    path('providers/', views.providers, name="providers"),
    path('providers/approve/<int:id>/', views.providers_appr, name="providers_appr"),
    path('customers/', views.customers, name="customers"),

    path('events/', views.events, name="events"),
    path('quatations/<int:id>/', views.quatations, name="quatations"),
    path('events/payments/', views.events_pay, name="events_pay"),
    path('events/reviews/<int:id>/', views.events_review, name="events_review"),

    path('projects/', views.projects, name="projects"),
    path('projects/quatations/<int:id>/', views.projects_qt, name="projects_qt"),
    path('projects/payments/', views.projects_pay, name="projects_pay"),
    path('projects/reviews/<int:id>/', views.projects_review, name="projects_review"),

    path('programs/', views.programs, name="programs"),
    path('programs/active/<int:id>/', views.program_active, name="program_active"),
    path('tickets/<int:id>/', views.tickets, name="tickets"),
    path('tickets/reviews/<int:id>/', views.tickets_review, name="tickets_review"),
    path('tickets/payments', views.tickets_pay, name="tickets_pay"),

    path('complaints/customers/', views.complaints_customer, name="complaints_customer"),
    path('complaints/providers/', views.complaints_provider, name="complaints_provider"),
    path('complaints/organizers/', views.complaints_organizer, name="complaints_organizer"),
    path('complaints/govts/', views.complaints_govt, name="complaints_govt"),


]