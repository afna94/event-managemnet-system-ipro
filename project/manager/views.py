import datetime

from django.shortcuts import get_object_or_404, render, reverse
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.http.response import HttpResponseRedirect

from main.decorators import allow_manager
from main.functions import generate_form_errors

from manager.models import Manager
from govt.models import Govt, ProjectRequest, ProjectReview, GovtComplaint
from organizer.models import Organizer, EventRequest, Program, EventReview, OrganizerComplaint
from customer.models import Customer, ProgramTicket, ProgramReview, ProgramPayment, CustomerComplaint
from provider.models import Provider, ProjectQuotation, EventQuotation, ProviderComplaint
from user.models import User


@login_required(login_url="/manager/login")
@allow_manager
def index(request):
    events = EventRequest.objects.all().count()
    projects = ProjectRequest.objects.all().count()
    programs= Program.objects.all().count()
    users=User.objects.all().count()
    conntext = {
        "title": "Manager Dashboard",
        "events":events,
        "projects":projects,
        "programs":programs,
        "users":users,

    }
    return render(request, 'manager/index.html', context=conntext)


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username and password:
            user = authenticate(request, username=username, password=password)
            if user is not None and user.is_manager:
                auth_login(request, user)

                return HttpResponseRedirect(reverse("manager:index"))
            else:
                context= {
                    "title": "Manager Login | Home",
                    "error": True,
                    "message": "Invalid credentials or not allowed user"
                }
                return render(request, "manager/login.html", context=context)
        else:
            context= {
                "title": "Manager Login | Home",
                "error": True,
                "message": "Invalid credentials or not allowed user"
            }
            return render(request, "manager/login.html", context=context)
    else:
        context= {
            "title" : "Manager Login | Home"
        }
        return render(request, "manager/login.html", context=context)



def logout(request):
    auth_logout(request)
    return HttpResponseRedirect(reverse("manager:login"))



@login_required(login_url="/manager/login")
@allow_manager
def account(request):
    user=request.user
    manager= Manager.objects.get(user=user)

    context= {
        "title": "Manager Dashboard | Account",
        "sub_title": "Profile",
        "name": "My Account",
        "manager":manager,
    }
    return render(request, "manager/account.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def govts(request):
    govts= Govt.objects.all()

    context= {
        "title": "Manager Dashboard |   Govts",
        "sub_title": "Users",
        "name": "Govts",
        "govts":govts,
    }
    return render(request, "manager/govts.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def govts_appr(request,id):
    govt= Govt.objects.get(id=id)
    user=govt.user
    user.is_active=True
    user.save()
    return HttpResponseRedirect(reverse("manager:govts"))



@login_required(login_url="/manager/login")
@allow_manager
def organizers(request):
    organizers= Organizer.objects.all()

    context= {
        "title": "Manager Dashboard | Organizers",
        "sub_title": "Users",
        "name": "Organizers",
        "organizers":organizers,
    }
    return render(request, "manager/organizers.html", context=context)



@login_required(login_url="/manager/login")
@allow_manager
def providers(request):
    providers= Provider.objects.all()

    context= {
        "title": "Manager Dashboard | Providers",
        "sub_title": "Users",
        "name": "Providers",
        "providers":providers,
    }
    return render(request, "manager/providers.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def providers_appr(request,id):
    provider= Provider.objects.get(id=id)
    user=provider.user
    user.is_active=True
    user.save()
    return HttpResponseRedirect(reverse("manager:providers"))


@login_required(login_url="/manager/login")
@allow_manager
def customers(request):
    customers= Customer.objects.all()

    context= {
        "title": "Manager Dashboard | Customers",
        "sub_title": "Users",
        "name": "Customers",
        "customers":customers,
    }
    return render(request, "manager/customers.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def events(request):
    events= EventRequest.objects.all()

    context= {
        "title": "Manager Dashboard | Events",
        "sub_title": "Events",
        "name": "Events",
        "events":events,
    }
    return render(request, "manager/events.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def quatations(request,id):
    event = get_object_or_404(EventRequest, id=id)
    quatations= EventQuotation.objects.filter(event=event)

    context= {
        "title": "Manager Dashboard | Quatations",
        "sub_title": "Event",
        "name": "Quatations",
        "quatations":quatations,
    }
    return render(request, "manager/quatations.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def projects(request):
    projects= ProjectRequest.objects.all()

    context= {
        "title": "Manager Dashboard | Projects",
        "sub_title": "Projects",
        "name": "Projects",
        "projects":projects,
    }
    return render(request, "manager/projects.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def projects_qt(request,id):
    project = get_object_or_404(ProjectRequest, id=id)
    quatations= ProjectQuotation.objects.filter(project=project)

    context= {
        "title": "Manager Dashboard | Quatations",
        "sub_title": "Project",
        "name": "Quatations",
        "quatations":quatations,
    }
    return render(request, "manager/projects-qt.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def programs(request):
    programs= Program.objects.all()

    context= {
        "title": "Manager Dashboard | Programs",
        "sub_title": "Programs",
        "name": "Programs",
        "programs":programs,
    }
    return render(request, "manager/programs.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def program_active(request,id):
    program= Program.objects.get(id=id)
    program.is_active=True
    program.save()

    return HttpResponseRedirect(reverse("manager:programs"))


@login_required(login_url="/manager/login")
@allow_manager
def tickets_review(request,id):
    program = Program.objects.get(id=id)
    ticket= ProgramTicket.objects.get(program=program)
    reviews= ProgramReview.objects.filter(ticket=ticket)

    context= {
        "title": "Manager Dashboard | reviews",
        "sub_title": "Program",
        "name": "reviews",
        "reviews":reviews,
    }
    return render(request, "manager/tickets-review.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def tickets(request,id):
    program = get_object_or_404(Program, id=id)
    tickets= ProgramTicket.objects.filter(program=program)

    context= {
        "title": "Manager Dashboard | Tickets",
        "sub_title": "Program",
        "name": "Tickets",
        "tickets":tickets,
    }
    return render(request, "manager/tickets.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def tickets_pay(request):
    payments= ProgramPayment.objects.all()

    context= {
        "title": "Manager Dashboard | payments",
        "sub_title": "Program",
        "name": "payments",
        "payments":payments,
    }
    return render(request, "manager/tickets-pay.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def projects_pay(request):
    payments= ProjectQuotation.objects.filter(is_approved=True)

    context= {
        "title": "Manager Dashboard | payments",
        "sub_title": "Program",
        "name": "payments",
        "payments":payments,
    }
    return render(request, "manager/projects-pay.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def events_pay(request):
    payments= EventQuotation.objects.filter(is_approved=True)

    context= {
        "title": "Manager Dashboard | payments",
        "sub_title": "Program",
        "name": "payments",
        "payments":payments,
    }
    return render(request, "manager/events-pay.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def events_review(request,id):
    req = EventRequest.objects.get(id=id)
    event = EventQuotation.objects.get(event=req)
    reviews= EventReview.objects.filter(event=event)

    context= {
        "title": "Manager Dashboard | reviews",
        "sub_title": "Program",
        "name": "reviews",
        "reviews":reviews,
    }
    return render(request, "manager/event-review.html", context=context)


@login_required(login_url="/manager/login")
@allow_manager
def projects_review(request,id):
    req = ProjectRequest.objects.get(id=id)
    project = ProjectQuotation.objects.get(project=req)
    reviews= ProjectReview.objects.filter(project=project)

    context= {
        "title": "Manager Dashboard | reviews",
        "sub_title": "Program",
        "name": "reviews",
        "reviews":reviews,
    }
    return render(request, "manager/project-review.html", context=context)



@login_required(login_url="/manager/login")
@allow_manager
def complaints_customer(request):

    instances = CustomerComplaint.objects.all()

    conntext = {
        "title": "Manager Compliants",
        "sub_title": "Program",
        "name": "reviews",
        "instances":instances,

    }
    return render(request, 'manager/cmplt-customer.html', context=conntext)



@login_required(login_url="/manager/login")
@allow_manager
def complaints_provider(request):

    instances = ProviderComplaint.objects.all()

    conntext = {
        "title": "Manager Compliants",
        "sub_title": "Program",
        "name": "reviews",
        "instances":instances,

    }
    return render(request, 'manager/cmplt-provider.html', context=conntext)



@login_required(login_url="/manager/login")
@allow_manager
def complaints_organizer(request):

    instances = OrganizerComplaint.objects.all()

    conntext = {
        "title": "Manager Compliants",
        "sub_title": "Program",
        "name": "reviews",
        "instances":instances,

    }
    return render(request, 'manager/cmplt-organizer.html', context=conntext)



@login_required(login_url="/manager/login")
@allow_manager
def complaints_govt(request):

    instances = GovtComplaint.objects.all()

    conntext = {
        "title": "Manager Compliants",
        "sub_title": "Program",
        "name": "reviews",
        "instances":instances,

    }
    return render(request, 'manager/cmplt-govt.html', context=conntext)