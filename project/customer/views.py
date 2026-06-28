import datetime

from django.shortcuts import get_object_or_404, render, reverse
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.http.response import HttpResponseRedirect
from django.db.models import Q

from main.decorators import allow_customer
from main.functions import generate_form_errors

from manager.models import Manager
from govt.models import Govt, ProjectRequest
from organizer.models import Organizer, EventRequest, Program
from customer.models import Customer, ProgramTicket, ProgramPayment, ProgramReview, CustomerComplaint
from provider.models import Provider, ProjectQuotation, EventQuotation
from customer.forms import UserForm
from user.models import User



@login_required(login_url="/login")
@allow_customer
def index(request):
    user=request.user
    customer=Customer.objects.get(user=user)
    today = str(datetime.date.today())
    events=Program.objects.filter(is_active=True).filter(Q(end_date__gte=today)|Q(end_date=None))[:5]
    conntext = {
        "title": "Customer Dashboard",
        "customer": customer,
        "events":events,
    }
    return render(request, 'customer/index.html', context=conntext)


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username and password:
            user = authenticate(request, username=username, password=password)
            if user is not None and user.is_customer:
                auth_login(request, user)

                return HttpResponseRedirect(reverse("customer:index"))
            else:
                context= {
                    "title": "Customer Login | Home",
                    "error": True,
                    "message": "Invalid credentials or not allowed user"
                }
                return render(request, "customer/login.html", context=context)
        else:
            context= {
                "title": "Customer Login | Home",
                "error": True,
                "message": "Invalid credentials or not allowed user"
            }
            return render(request, "customer/login.html", context=context)
    else:
        context= {
            "title" : "Customer Login | Home"
        }
        return render(request, "customer/login.html", context=context)



def logout(request):
    auth_logout(request)
    return HttpResponseRedirect(reverse("customer:login"))



@login_required(login_url="/login")
@allow_customer
def account(request):
    user=request.user
    customer= Customer.objects.get(user=user)
    bookings=ProgramTicket.objects.filter(customer=customer)

    context= {
        "title": "Customer Dashboard | Account",
        "sub_tittle": "Profile",
        "name": "My Account",
        "customer":customer,
        "bookings":bookings,
    }
    return render(request, "customer/account.html", context=context)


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
                is_customer=True
            )

            customer = Customer.objects.create(
                user=user,
                name=user.first_name,
            )
            customer.save()

            user.save()

            return HttpResponseRedirect(reverse("customer:login"))
        else:
            message = generate_form_errors(form)
            form = UserForm()
            context= {
                "title": "Customer Register",
                "error": True,
                "message": message,
                "form": form,
            }
            return render(request, "customer/register.html", context=context)

    else:
        form = UserForm()
        context= {
            "title": "Customer Register",
            "form": form,
        }
        return render(request, "customer/register.html", context=context)
    

@login_required(login_url="/login")
@allow_customer
def events(request):
    user=request.user
    customer= Customer.objects.get(user=user)
    today = str(datetime.date.today())
    events=Program.objects.filter(is_active=True).filter(Q(end_date__gte=today)|Q(end_date=None))

    context= {
        "title": "Customer Dashboard | Events",
        "customer":customer,
        "events":events,
    }
    return render(request, "customer/events.html", context=context)


@login_required(login_url="/login")
@allow_customer
def book(request,id):
    user=request.user
    customer= Customer.objects.get(user=user)
    program=Program.objects.get(id=id)
    organizer=program.organizer
    amount=program.price

    if request.method == "POST":
        qty=request.POST.get('qty')
        amount=float(amount) * float(qty)

        ticket= ProgramTicket.objects.create(
            qty=qty,
            amount=amount,
            program=program,
            customer=customer,
            organizer=organizer,
            end_date=program.end_date,
        )

        program_qty=int(program.qty) - int(qty)
        program.qty=program_qty
        program.save()

        payment=ProgramPayment.objects.create(
            customer=customer,
            program=ticket,
            organizer=organizer,
            amount=amount
        )
        payment.save()
        ticket.save()

        return HttpResponseRedirect(reverse("customer:account"))
    context= {
        "title": "Customer Dashboard | programs",
        "customer":customer,
        "program":program,
    }
    return render(request, "customer/event.html", context=context)


@login_required(login_url="/login")
@allow_customer
def review(request,id):
    user=request.user
    customer= Customer.objects.get(user=user)
    program=ProgramTicket.objects.get(id=id)
    payment=ProgramPayment.objects.get(program=program)

    if request.method == "POST":
        title=request.POST.get('title')
        description=request.POST.get('description')


        review= ProgramReview.objects.create(
            title=title,
            description=description,
            ticket=program,
            customer=customer,
            payment=payment,
        )

        program.is_review=True
        program.save()

        review.save()

        return HttpResponseRedirect(reverse("customer:account"))
    context= {
        "title": "Customer Dashboard | Review",
        "customer":customer,
        "program":program,
    }
    return render(request, "customer/review.html", context=context)


@login_required(login_url="/login")
@allow_customer
def review_read(request,id):
    user=request.user
    program= ProgramTicket.objects.get(id=id)
    review=ProgramReview.objects.get(ticket=program)

    context= {
        "title": "Customer Dashboard | Account",
        "sub_tittle": "Profile",
        "name": "My Account",
        "program":program,
        "review":review,
    }
    return render(request, "customer/review-read.html", context=context)


@login_required(login_url="/login")
@allow_customer
def cancels(request):
    user=request.user
    customer = Customer.objects.get(user=user)
    today = str(datetime.date.today())
    bookings=ProgramTicket.objects.filter(customer=customer).filter(Q(end_date__gte=today)|Q(end_date=None))

    context= {
        "title": "Customer Dashboard | Account",
        "sub_tittle": "Profile",
        "name": "My Account",
        "bookings":bookings,
    }
    return render(request, "customer/cancels.html", context=context)



@login_required(login_url="/login")
@allow_customer
def cancel(request,id):
    instance = ProgramTicket.objects.get(id=id)
    instance.is_cancel = True
    instance.save()
    return HttpResponseRedirect(reverse("customer:account"))



@login_required(login_url="/login")
@allow_customer
def complaint(request):
    user=request.user
    customer= Customer.objects.get(user=user)

    instances = CustomerComplaint.objects.filter(customer=customer)

    if request.method == "POST":
        title=request.POST.get('title')
        description=request.POST.get('description')


        complaint= CustomerComplaint.objects.create(
            title=title,
            description=description,
            customer=customer,
        )

        complaint.save()

        return HttpResponseRedirect(reverse("customer:index"))
    context= {
        "title": "Customer Dashboard | Complaint",
        "customer":customer,
        "instances":instances,
    }
    return render(request, "customer/complaint.html", context=context)