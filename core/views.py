
from django.shortcuts import render, redirect
from django.contrib import messages

from accounts.forms import StudentRegistrationForm
from accounts.models import User, StudentProfile
from accounts.utils import send_verification_email

from .models import NewsArticle




def home(request):
    return render(request, 'home.html')


def student_register(request):

    if request.method == 'POST':

        form = StudentRegistrationForm(request.POST)

        if form.is_valid():

            # Create the student account
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
                role=User.Role.STUDENT,
                email_verified=False
            )

            # Create the student profile
            StudentProfile.objects.create(
                user=user,
                full_name=form.cleaned_data['full_name'],
                phone_number=(
                    form.cleaned_data['country_code']
                    + form.cleaned_data['phone']
                ),
                institution=form.cleaned_data['institution'],
                study_level=form.cleaned_data['study_level'],
                course=form.cleaned_data['course'],
                year_of_study=form.cleaned_data['year_of_study'],
                faculty=form.cleaned_data['faculty'],
                country=form.cleaned_data['country'],
                city=form.cleaned_data['city']
            )

            # Send the verification email
            #send_verification_email(user, request)

            messages.success(
                request,
                'Your student account has been created successfully. You can now log in.')

            return redirect('student_register')

    else:
        form = StudentRegistrationForm()

    return render(
        request,
        'student_register.html',
        {'form': form}
    )


from .models import NewsArticle


def student_news(request):
    articles = NewsArticle.objects.filter(
        is_published=True
    ).select_related('author').order_by('-published_at', '-created_at')

    return render(request, 'student_news.html', {
        'articles': articles
    })