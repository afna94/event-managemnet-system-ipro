import datetime

from django.shortcuts import get_object_or_404, render, reverse
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.http.response import HttpResponseRedirect

from main.decorators import allow_govt
from main.functions import generate_form_errors

from manager.models import Manager
from govt.models import Govt, ProjectRequest, ProjectReview, GovtComplaint
from organizer.models import Organizer, EventRequest, Program
from customer.models import Customer, ProgramTicket
from provider.models import Provider, ProjectQuotation, EventQuotation
from customer.forms import UserForm
from user.models import User


@login_required(login_url="/govt/login")
@allow_govt
def index(request):
    user=request.user
    govt=Govt.objects.get(user=user)
    projects=ProjectRequest.objects.filter(govt=govt)
    conntext = {
        "title": "Govt. Dashboard",
        "projects":projects,
    }
    return render(request, 'govt/index.html', context=conntext)


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username and password:
            user = authenticate(request, username=username, password=password)
            if user is not None and user.is_govt:
                auth_login(request, user)

                return HttpResponseRedirect(reverse("govt:index"))
            else:
                context= {
                    "title": "Govt Login | Home",
                    "error": True,
                    "message": "Invalid credentials or not allowed user"
                }
                return render(request, "govt/login.html", context=context)
        else:
            context= {
                "title": "Govt. Login | Home",
                "error": True,
                "message": "Invalid credentials or not allowed user"
            }
            return render(request, "govt/login.html", context=context)
    else:
        context= {
            "title" : "Govt. Login | Home"
        }
        return render(request, "govt/login.html", context=context)



def logout(request):
    auth_logout(request)
    return HttpResponseRedirect(reverse("govt:login"))



@login_required(login_url="/govt/login")
@allow_govt
def account(request):
    user=request.user
    govt= Govt.objects.get(user=user)

    context= {
        "title": "Govt. Dashboard | Account",
        "sub_tittle": "Profile",
        "name": "My Account",
        "govt":govt,
    }
    return render(request, "govt/account.html", context=context)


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
                is_govt=True,
                is_active=False
            )

            govt = Govt.objects.create(
                user=user,
                name=user.first_name,
                file=file,
            )
            govt.save()

            user.save()

            return HttpResponseRedirect(reverse("govt:login"))
        else:
            message = generate_form_errors(form)
            form = UserForm()
            context= {
                "title": "Govt Register",
                "error": True,
                "message": message,
                "form": form,
            }
            return render(request, "govt/register.html", context=context)

    else:
        form = UserForm()
        context= {
            "title": "Govt. Register",
            "form": form,
        }
        return render(request, "govt/register.html", context=context)
    

@login_required(login_url="/govt/login")
@allow_govt
def project_req(request):
    user=request.user
    govt= Govt.objects.get(user=user)

    if request.method == "POST":
        title = request.POST.get("title")
        description= request.POST.get("description")
        quote= request.FILES.get("quote")
        end_date= request.POST.get("end_date")

        if title and description:

            project = ProjectRequest.objects.create(
                title = title,
                description = description,
                quote = quote,
                end_date = end_date,
                govt=govt,
            )

            project.save()

            return HttpResponseRedirect(reverse("govt:index"))
        else:

            context= {
                "title": "Govt project",
                "error": True,
                "message": "message",
            }
            return render(request, "govt/project-add.html", context=context)

    else:
        context= {
            "title": "Govt. project",
        }
        return render(request, "govt/project-add.html", context=context)
    

@login_required(login_url="/govt/login")
@allow_govt
def quotes(request,id):
    user=request.user
    govt=Govt.objects.get(user=user)
    project=ProjectRequest.objects.get(id=id)
    quotes=ProjectQuotation.objects.filter(project=project)
    approved=ProjectQuotation.objects.filter(project=project,is_approved=True)
    conntext = {
        "title": "GOVT. Dashboard",
        "quotes":quotes,
        "govt":govt,
        "project":project,
        "approved":approved,
    }
    return render(request, 'govt/quotes.html', context=conntext)


@login_required(login_url="/govt/login")
@allow_govt
def approve(request, id):
    quote=ProjectQuotation.objects.get(id=id)
    quote.is_approved=True
    quote.save()
    return HttpResponseRedirect(reverse("govt:index"))


@login_required(login_url="/govt/login")
@allow_govt
def payment(request,id):
    user=request.user
    govt=Govt.objects.get(user=user)
    quote=ProjectQuotation.objects.get(id=id)
    project=quote.project
    conntext = {
        "title": "Govt Dashboard",
        "quote":quote,
        "govt":govt,
        "project":project
    }
    return render(request, 'govt/payment.html', context=conntext)


@login_required(login_url="/govt/login")
@allow_govt
def paid(request, id):
    quote=ProjectQuotation.objects.get(id=id)
    quote.is_paid=True
    quote.save()
    return HttpResponseRedirect(reverse("govt:index"))


@login_required(login_url="/govt/login")
@allow_govt
def review(request, id):
    user=request.user
    govt= Govt.objects.get(user=user)
    project=ProjectQuotation.objects.get(id=id)
    provider=project.provider

    if request.method == "POST":
        title = request.POST.get("title")
        description= request.POST.get("description")

        if title and description:

            review = ProjectReview.objects.create(
                title = title,
                description = description,
                govt=govt,
                project=project,
                provider=provider
            )

            project.is_reviewed=True
            project.save()

            review.save()

            return HttpResponseRedirect(reverse("govt:index"))
        else:

            context= {
                "title": "Govt project",
                "error": True,
                "message": "message",
                "project":project
            }
            return render(request, "govt/review-add.html", context=context)

    else:
        context= {
            "title": "Govt. review",
            "project":project
        }
        return render(request, "govt/review-add.html", context=context)
    

@login_required(login_url="/govt/login")
@allow_govt
def review_read(request, id):
    user=request.user
    user=request.user
    govt= Govt.objects.get(user=user)
    project=ProjectQuotation.objects.get(id=id)
    review=ProjectReview.objects.filter(project=project)

    context= {
        "title": "Govt. review",
        "project":project,
        "review":review
    }
    return render(request, "govt/review-read.html", context=context)


@login_required(login_url="/organizer/login")
@allow_govt
def provider_reviews(request, id):

    provider = Provider.objects.get(id=id)

    reviews=ProjectReview.objects.filter(provider=provider)

    context= {
        "title": "organizer review",
        "reviews":reviews,
        "provider":provider,
    }
    return render(request, "govt/provider-review.html", context=context)



@login_required(login_url="/login")
@allow_govt
def complaint(request):
    user=request.user
    govt= Govt.objects.get(user=user)

    instances = GovtComplaint.objects.filter(govt=govt)

    if request.method == "POST":
        title=request.POST.get('title')
        description=request.POST.get('description')


        complaint= GovtComplaint.objects.create(
            title=title,
            description=description,
            govt=govt,
        )

        complaint.save()

        return HttpResponseRedirect(reverse("govt:index"))
    context= {
        "title": "Govt Dashboard | Complaint",
        "govt":govt,
        "instances":instances,
    }
    return render(request, "govt/complaint.html", context=context)