import datetime

from django.shortcuts import get_object_or_404, render, reverse
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.http.response import HttpResponseRedirect

from main.decorators import allow_organizer
from main.functions import generate_form_errors

from manager.models import Manager
from govt.models import Govt, ProjectRequest
from organizer.models import Organizer, EventRequest, Program, EventReview, OrganizerComplaint
from customer.models import Customer, ProgramTicket, ProgramReview, ProgramPayment
from provider.models import Provider, ProjectQuotation, EventQuotation
from customer.forms import UserForm
from user.models import User


@login_required(login_url="/organizer/login")
@allow_organizer
def index(request):
    user=request.user
    organizer=Organizer.objects.get(user=user)
    events=EventRequest.objects.filter(organizer=organizer)
    programs=Program.objects.filter(organizer=organizer)
    conntext = {
        "title": "Organizer Dashboard",
        "events":events,
        "programs":programs,
    }
    return render(request, 'organizer/index.html', context=conntext)


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username and password:
            user = authenticate(request, username=username, password=password)
            if user is not None and user.is_organizer:
                auth_login(request, user)

                return HttpResponseRedirect(reverse("organizer:index"))
            else:
                context= {
                    "title": "Organizer Login | Home",
                    "error": True,
                    "message": "Invalid credentials or not allowed user"
                }
                return render(request, "organizer/login.html", context=context)
        else:
            context= {
                "title": "Organizer. Login | Home",
                "error": True,
                "message": "Invalid credentials or not allowed user"
            }
            return render(request, "organizer/login.html", context=context)
    else:
        context= {
            "title" : "Organizer. Login | Home"
        }
        return render(request, "organizer/login.html", context=context)



def logout(request):
    auth_logout(request)
    return HttpResponseRedirect(reverse("organizer:login"))



@login_required(login_url="/organizer/login")
@allow_organizer
def account(request):
    user=request.user
    organizer= Organizer.objects.get(user=user)

    context= {
        "title": "  Organizer Dashboard | Account",
        "sub_tittle": "Profile",
        "name": "My Account",
        "organizer":organizer,
    }
    return render(request, "organizer/account.html", context=context)


def register(request):

    if request.method == "POST":
        form = UserForm(request.POST,request.FILES)
        if form.is_valid():
            instance = form.save(commit=False)

            user = User.objects.create_user(
                username = instance.username,
                password = instance.password,
                email = instance.email,
                first_name = instance.first_name,
                mobile = instance.mobile,
                is_organizer=True
            )

            organizer = Organizer.objects.create(
                user=user,
                name=user.first_name,
            )
            organizer.save()

            user.save()

            return HttpResponseRedirect(reverse("organizer:login"))
        else:
            message = generate_form_errors(form)
            form = UserForm()
            context= {
                "title": "Organizer Register",
                "error": True,
                "message": message,
                "form": form,
            }
            return render(request, "organizer/register.html", context=context)

    else:
        form = UserForm()
        context= {
            "title": "Organizer. Register",
            "form": form,
        }
        return render(request, "organizer/register.html", context=context)
    

@login_required(login_url="/govt/login")
@allow_organizer
def event_add(request):
    user=request.user
    organizer=Organizer.objects.get(user=user)

    if request.method == "POST":
        name = request.POST.get("name")
        description= request.POST.get("description")
        budget= request.POST.get("budget")
        end_date= request.POST.get("end_date")

        if name and description:

            event = EventRequest.objects.create(
                name = name,
                description = description,
                budget = budget,
                end_date = end_date,
                organizer=organizer,
            )

            event.save()

            return HttpResponseRedirect(reverse("organizer:index"))
        else:

            context= {
                "title": "Organizer Event",
                "error": True,
                "message": "message",
            }
            return render(request, "organizer/event-add.html", context=context)

    else:
        context= {
            "title": "Organizer Event",
        }
        return render(request, "organizer/event-add.html", context=context)
    


@login_required(login_url="/govt/login")
@allow_organizer
def program_add(request):
    user=request.user
    organizer=Organizer.objects.get(user=user)

    if request.method == "POST":
        name = request.POST.get("name")
        description= request.POST.get("description")
        image= request.FILES.get("image")
        file= request.FILES.get("file")
        price= request.POST.get("price")
        location= request.POST.get("location")
        program_date= request.POST.get("program_date")
        end_date= request.POST.get("end_date")
        qty= request.POST.get("qty")
        program_time= request.POST.get("time")

        if name and description:

            program = Program.objects.create(
                name = name,
                description = description,
                image = image,
                price = price,
                location= location,
                program_date = program_date,
                qty = qty,
                end_date = end_date,
                organizer=organizer,
                program_time=program_time,
                file=file,
            )

            program.save()

            return HttpResponseRedirect(reverse("organizer:index"))
        else:

            context= {
                "title": "Organizer program",
                "error": True,
                "message": "message",
            }
            return render(request, "organizer/program-add.html", context=context)

    else:
        context= {
            "title": "Organizer program",
        }
        return render(request, "organizer/program-add.html", context=context)
    


@login_required(login_url="/organizer/login")
@allow_organizer
def program(request,id):
    user=request.user
    organizer=Organizer.objects.get(user=user)
    program=Program.objects.get(id=id)
    bookings=ProgramTicket.objects.filter(program=program)
    conntext = {
        "title": "Organizer Dashboard",
        "bookings":bookings,
        "organizer":organizer,
    }
    return render(request, 'organizer/tickets.html', context=conntext)


@login_required(login_url="/organizer/login")
@allow_organizer
def reviews(request,id):
    user=request.user
    organizer=Organizer.objects.get(user=user)
    program=ProgramTicket.objects.get(id=id)
    reviews=ProgramReview.objects.filter(ticket=program)
    conntext = {
        "title": "Organizer Dashboard",
        "reviews":reviews,
        "organizer":organizer,
    }
    return render(request, 'organizer/feedback.html', context=conntext)


@login_required(login_url="/organizer/login")
@allow_organizer
def refund(request,id):
    user=request.user
    organizer=Organizer.objects.get(user=user)
    instance = ProgramTicket.objects.get(id=id)
    instance.is_refund = True
    ticket_qty = instance.qty
    payment = ProgramPayment.objects.get(program=instance)
    payment.is_paid =False
    payment.is_refund =True

    program = instance.program
    program.qty += ticket_qty

    program.save()
    payment.save()
    instance.save()
    return HttpResponseRedirect(reverse("organizer:index"))


@login_required(login_url="/organizer/login")
@allow_organizer
def quotes(request,id):
    user=request.user
    organizer=Organizer.objects.get(user=user)
    event=EventRequest.objects.get(id=id)
    quotes=EventQuotation.objects.filter(event=event)
    approved=EventQuotation.objects.filter(event=event,is_approved=True)
    conntext = {
        "title": "Organizer Dashboard",
        "quotes":quotes,
        "organizer":organizer,
        "event":event,
        "approved":approved
    }
    return render(request, 'organizer/quotes.html', context=conntext)


@login_required(login_url="/organizer/login")
@allow_organizer
def approve(request, id):
    quote=EventQuotation.objects.get(id=id)
    quote.is_approved=True
    quote.save()
    return HttpResponseRedirect(reverse("organizer:index"))


@login_required(login_url="/organizer/login")
@allow_organizer
def payment(request,id):
    user=request.user
    organizer=Organizer.objects.get(user=user)
    quote=EventQuotation.objects.get(id=id)
    event=quote.event
    conntext = {
        "title": "Organizer Dashboard",
        "quote":quote,
        "organizer":organizer,
        "event":event
    }
    return render(request, 'organizer/payment.html', context=conntext)


@login_required(login_url="/organizer/login")
@allow_organizer
def paid(request, id):
    quote=EventQuotation.objects.get(id=id)
    quote.is_paid=True
    quote.save()
    return HttpResponseRedirect(reverse("organizer:index"))


@login_required(login_url="/organizer/login")
@allow_organizer
def review(request, id):
    user=request.user
    organizer= Organizer.objects.get(user=user)
    event=EventQuotation.objects.get(id=id)
    provider=event.provider

    if request.method == "POST":
        title = request.POST.get("title")
        description= request.POST.get("description")

        if title and description:

            review = EventReview.objects.create(
                title = title,
                description = description,
                organizer=organizer,
                event=event,
                provider=provider
            )

            event.is_reviewed=True
            event.save()

            review.save()

            return HttpResponseRedirect(reverse("organizer:index"))
        else:

            context= {
                "title": "organizer project",
                "error": True,
                "message": "message",
                "event":event
            }
            return render(request, "organizer/review-add.html", context=context)

    else:
        context= {
            "title": "organizer review",
            "event":event
        }
        return render(request, "organizer/review-add.html", context=context)
    

@login_required(login_url="/organizer/login")
@allow_organizer
def review_read(request, id):
    user=request.user
    organizer= Organizer.objects.get(user=user)
    event=EventQuotation.objects.get(id=id)
    review=EventReview.objects.filter(event=event)

    context= {
        "title": "organizer review",
        "event":event,
        "review":review
    }
    return render(request, "organizer/review-read.html", context=context)


@login_required(login_url="/organizer/login")
@allow_organizer
def provider_reviews(request, id):
    user=request.user
    organizer= Organizer.objects.get(user=user)

    provider = Provider.objects.get(id=id)

    reviews=EventReview.objects.filter(provider=provider)

    context= {
        "title": "organizer review",
        "reviews":reviews,
        "provider":provider,
    }
    return render(request, "organizer/provider-review.html", context=context)



@login_required(login_url="/login")
@allow_organizer
def complaint(request):
    user=request.user
    organizer= Organizer.objects.get(user=user)

    instances = OrganizerComplaint.objects.filter(organizer=organizer)

    if request.method == "POST":
        title=request.POST.get('title')
        description=request.POST.get('description')


        complaint= OrganizerComplaint.objects.create(
            title=title,
            description=description,
            organizer=organizer,
        )

        complaint.save()

        return HttpResponseRedirect(reverse("organizer:index"))
    context= {
        "title": "Organizer Dashboard | Complaint",
        "organizer":organizer,
        "instances":instances,
    }
    return render(request, "organizer/complaint.html", context=context)