import datetime

from django.shortcuts import get_object_or_404, render, reverse
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.http.response import HttpResponseRedirect
from django.db.models import Q

from main.decorators import allow_provider
from main.functions import generate_form_errors

from manager.models import Manager
from govt.models import Govt, ProjectRequest, ProjectReview
from organizer.models import Organizer, EventRequest, Program, EventReview
from customer.models import Customer, ProgramTicket
from provider.models import Provider, ProjectQuotation, EventQuotation, ProviderComplaint
from customer.forms import UserForm
from user.models import User


@login_required(login_url="/provider/login")
@allow_provider
def index(request):
    user=request.user
    provider=Provider.objects.get(user=user)
    today = str(datetime.date.today())

    projects=ProjectRequest.objects.all().filter(Q(end_date__gte=today)|Q(end_date=None))
    events=EventRequest.objects.all().filter(Q(end_date__gte=today)|Q(end_date=None))
    conntext = {
        "title": "Provider Dashboard",
        "projects":projects,
        "events":events,
    }
    return render(request, 'provider/index.html', context=conntext)


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username and password:
            user = authenticate(request, username=username, password=password)
            if user is not None and user.is_provider:
                auth_login(request, user)

                return HttpResponseRedirect(reverse("provider:index"))
            else:
                context= {
                    "title": "Provider Login | Home",
                    "error": True,
                    "message": "Invalid credentials or not allowed user"
                }
                return render(request, "provider/login.html", context=context)
        else:
            context= {
                "title": "Provider Login | Home",
                "error": True,
                "message": "Invalid credentials or not allowed user"
            }
            return render(request, "provider/login.html", context=context)
    else:
        context= {
            "title" : "Provider Login | Home"
        }
        return render(request, "provider/login.html", context=context)



def logout(request):
    auth_logout(request)
    return HttpResponseRedirect(reverse("provider:login"))



@login_required(login_url="/provider/login")
@allow_provider
def account(request):
    user=request.user
    provider= Provider.objects.get(user=user)

    context= {
        "title": "Provider Dashboard | Account",
        "sub_tittle": "Profile",
        "name": "My Account",
        "provider":provider,
    }
    return render(request, "provider/account.html", context=context)


def register(request):

    if request.method == "POST":
        form = UserForm(request.POST,request.FILES)
        file= request.FILES.get("file")
        if form.is_valid():
            instance = form.save(commit=False)

            user = User.objects.create_user(
                username = instance.username,
                password = instance.password,
                email = instance.email,
                first_name = instance.first_name,
                mobile = instance.mobile,
                is_provider=True,
                is_active=False
            )

            provider = Provider.objects.create(
                user=user,
                name=user.first_name,
                file=file,
            )
            provider.save()

            user.save()

            return HttpResponseRedirect(reverse("provider:login"))
        else:
            message = generate_form_errors(form)
            form = UserForm()
            context= {
                "title": "Provider Register",
                "error": True,
                "message": message,
                "form": form,
            }
            return render(request, "provider/register.html", context=context)

    else:
        form = UserForm()
        context= {
            "title": "Provider Register",
            "form": form,
        }
        return render(request, "provider/register.html", context=context)
    

@login_required(login_url="/login")
@allow_provider
def project(request,id):
    user=request.user
    provider= Provider.objects.get(user=user)
    project=ProjectRequest.objects.get(id=id)
    quotations=ProjectQuotation.objects.filter(project=project)
    myquote=0

    if ProjectQuotation.objects.filter(provider=provider).exists():
        myquote=ProjectQuotation.objects.filter(provider=provider,project=project)

    if request.method == "POST":
        title=request.POST.get('title')
        description=request.POST.get('description')
        amount=request.POST.get('amount')
        quotes=request.FILES.get('quote')



        quote= ProjectQuotation.objects.create(
            title=title,
            amount=amount,
            description=description,
            provider=provider,
            project=project,
            quote=quotes,
        )

        quote.save()

        return HttpResponseRedirect(reverse("provider:index"))
    context= {
        "title": "Provider Dashboard | Project",
        "provider":provider,
        "project":project,
        "quotations":quotations,
        "myquote":myquote,
    }
    return render(request, "provider/project-quote.html", context=context)


@login_required(login_url="/login")
@allow_provider
def event(request,id):
    user=request.user
    provider= Provider.objects.get(user=user)
    event=EventRequest.objects.get(id=id)
    quotations=EventQuotation.objects.filter(event=event)
    myquote=0

    if EventQuotation.objects.filter(provider=provider).exists():
        myquote=EventQuotation.objects.filter(provider=provider,event=event)


    if request.method == "POST":
        title=request.POST.get('title')
        description=request.POST.get('description')
        amount=request.POST.get('amount')
        quotes=request.FILES.get('quote')


        quote= EventQuotation.objects.create(
            title=title,
            amount=amount,
            description=description,
            provider=provider,
            event=event,
            quote=quotes,
        )

        quote.save()

        return HttpResponseRedirect(reverse("provider:index"))
    context= {
        "title": "Provider Dashboard | event",
        "provider":provider,
        "event":event,
        "quotations":quotations,
        "myquote":myquote,
    }
    return render(request, "provider/event-quote.html", context=context)


@login_required(login_url="/login")
@allow_provider
def myqoute(request):
    user=request.user
    provider= Provider.objects.get(user=user)
    myquotes=ProjectQuotation.objects.filter(provider=provider)
    quotes=EventQuotation.objects.filter(provider=provider)

    context= {
        "title": "Provider Dashboard | event",
        "provider":provider,
        "myquotes":myquotes,
        "quotes":quotes,
    }
    return render(request, "provider/quotes.html", context=context)


@login_required(login_url="/login")
@allow_provider
def p_review(request, id):
    user=request.user
    provider= Provider.objects.get(user=user)
    project=ProjectQuotation.objects.get(id=id)
    review=ProjectReview.objects.filter(project=project)

    context= {
        "title": "provider review",
        "project":project,
        "review":review
    }
    return render(request, "provider/review-p.html", context=context)


@login_required(login_url="/login")
@allow_provider
def e_review(request, id):
    user=request.user
    provider= Provider.objects.get(user=user)
    event=EventQuotation.objects.get(id=id)
    review=EventReview.objects.filter(event=event)

    context= {
        "title": "provider review",
        "event":event,
        "review":review
    }
    return render(request, "provider/review-e.html", context=context)



@login_required(login_url="/login")
@allow_provider
def complaint(request):
    user=request.user
    provider= Provider.objects.get(user=user)

    instances = ProviderComplaint.objects.filter(provider=provider)

    if request.method == "POST":
        title=request.POST.get('title')
        description=request.POST.get('description')


        complaint= ProviderComplaint.objects.create(
            title=title,
            description=description,
            provider=provider,
        )

        complaint.save()

        return HttpResponseRedirect(reverse("provider:index"))
    context= {
        "title": "Provider Dashboard | Complaint",
        "provider":provider,
        "instances":instances,
    }
    return render(request, "provider/complaint.html", context=context)