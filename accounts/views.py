from django.shortcuts import render

from django.shortcuts import redirect
from django.contrib import messages
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_str

from .models import User
from .tokens import email_verification_token

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from core.models import NewsArticle
from .forms import GuestRegistrationForm
from django.shortcuts import get_object_or_404

from django.utils import timezone
from .forms import GuestPostForm

from .forms import ModuleForm

from .forms import (
    GuestRegistrationForm,
    TutorRegistrationForm
)
from accounts.models import User, StudentProfile, TutorProfile, Module



def verify_email(request, uidb64, token):

    try:
        # Decode the user ID from the verification link
        uid = force_str(urlsafe_base64_decode(uidb64))

        # Find the corresponding user
        user = User.objects.get(pk=uid, role=User.Role.STUDENT)

    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    # Check whether the user and token are valid
    if user is not None and email_verification_token.check_token(user, token):

        if not user.email_verified:
            user.email_verified = True
            user.save(update_fields=['email_verified'])

            messages.success(
                request,
                'Your email has been successfully verified. You can now log in.'
            )
        else:
            messages.info(
                request,
                'Your email address has already been verified.'
            )

        return redirect('student_login')

    messages.error(
        request,
        'This verification link is invalid or has expired.'
    )

    return redirect('student_register')

def student_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        # Check the login details
        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            # Only allow student accounts
            if user.role != User.Role.STUDENT:
                messages.error(
                    request,
                    'This login page is for students only.'
                )
                return redirect('student_login')

            # Check email verification
            #Temporarily disabled email verification
            #if not user.email_verified:
            #    messages.error(
            #        request,
            #        'Please verify your email before logging in.'
            #    )
            #    return redirect('student_login')

            # Log the student in
            login(request, user)

            return redirect('student_dashboard')

        else:
            messages.error(
                request,
                'Incorrect username or password.'
            )

    return render(request, 'student_login.html')


@login_required(login_url='student_login')
def student_dashboard(request):

    if request.user.role != User.Role.STUDENT:
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('student_login')

    return render(
        request,
        'student_dashboard.html'
    )
    
@login_required(login_url='student_login')
def student_home(request):

    if request.user.role != User.Role.STUDENT:
        messages.error(
            request,
            'You do not have permission to access this page.'
        )
        return redirect('student_login')

    return render(
        request,
        'student_home.html'
    )
    #SiteInnovators225@gmail.com
    #Nagasaki2026

@login_required(login_url='student_login')
def student_profile(request):
    if request.user.role != User.Role.STUDENT:
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('student_login')

    profile = request.user.student_profile

    return render(request, 'student_profile.html', {
        'profile': profile
    })



@login_required(login_url='guest_login')
def guest_home(request):
    if request.user.role != User.Role.GUEST:
        messages.error(
            request,
            'This page is for guest accounts only.'
        )
        return redirect('guest_login')

    articles = NewsArticle.objects.filter(
        is_published=True
    ).select_related('author').order_by('-published_at', '-created_at')[:3]

    return render(request, 'guest_home.html', {
        'articles': articles
    })
    
@login_required(login_url='guest_login')
def guest_posts(request):
    if request.user.role != User.Role.GUEST:
        messages.error(request, 'This page is for guest accounts only.')
        return redirect('guest_login')

    posts = NewsArticle.objects.filter(
        author=request.user
    ).order_by('-created_at')

    return render(request, 'guest_post.html', {
        'posts': posts
    })

@login_required(login_url='guest_login')
def guest_news(request):
    if request.user.role != User.Role.GUEST:
        messages.error(
            request,
            'This page is for guest accounts only.'
        )
        return redirect('guest_login')

    articles = NewsArticle.objects.filter(
        is_published=True
    ).select_related('author').order_by(
        '-published_at', '-created_at'
    )

    return render(request, 'guest-news.html', {
        'articles': articles
    })
    
#Guest Registration view
def guest_register(request):
    if request.method == 'POST':
        form = GuestRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(
                request,
                'Your Guest account has been created successfully!'
            )

            return redirect('guest_home')
    else:
        form = GuestRegistrationForm()

    return render(request, 'guest_register.html', {
        'form': form
    })
    

def guest_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            if user.role == User.Role.GUEST:
                login(request, user)
                messages.success(request, 'Welcome back to TeachMe!')
                return redirect('guest_home')

            messages.error(
                request,
                'This login page is for guest accounts only.'
            )
        else:
            messages.error(
                request,
                'Invalid username or password.'
            )

    return render(request, 'guest_login.html')

@login_required(login_url='guest_login')
def guest_logout(request):
    if request.user.role != User.Role.GUEST:
        return redirect('guest_login')

    logout(request)
    messages.success(request, 'You have been logged out successfully.')

    return redirect('guest_login')

#guest profile
@login_required(login_url='guest_login')
def guest_profile(request):
    if request.user.role != User.Role.GUEST:
        messages.error(
            request,
            'This page is for guest accounts only.'
        )
        return redirect('guest_login')

    return render(request, 'guest_profile.html')


@login_required(login_url='guest_login')
def guest_create_post(request):
    if request.user.role != User.Role.GUEST:
        messages.error(request, 'Only guest accounts can create posts.')
        return redirect('guest_login')

    if request.method == 'POST':
        form = GuestPostForm(request.POST, request.FILES)

        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.is_published = True
            post.published_at = timezone.now()
            post.save()

            messages.success(
                request,
                'Your article has been published successfully!'
            )

            return redirect('guest_posts')
    else:
        form = GuestPostForm()

    return render(request, 'guest_create_post.html', {
        'form': form
    })


@login_required(login_url='guest_login')
def guest_edit_post(request, post_id):
    if request.user.role != User.Role.GUEST:
        messages.error(request, 'Only guest accounts can edit posts.')
        return redirect('guest_login')

    post = get_object_or_404(
        NewsArticle,
        id=post_id,
        author=request.user
    )

    if request.method == 'POST':
        form = GuestPostForm(
            request.POST,
            request.FILES,
            instance=post
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your article has been updated successfully!'
            )

            return redirect('guest_posts')
    else:
        form = GuestPostForm(instance=post)

    return render(request, 'guest_edit_post.html', {
        'form': form,
        'post': post
    })
    

@login_required(login_url='guest_login')
def guest_delete_post(request, post_id):

    if request.user.role != User.Role.GUEST:
        messages.error(request, 'Only guest accounts can delete posts.')
        return redirect('guest_login')

    post = get_object_or_404(
        NewsArticle,
        id=post_id,
        author=request.user
    )

    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Your article has been deleted successfully!')
        return redirect('guest_posts')

    return render(
        request,
        'guest_delete_post.html',
        {'post': post}
    )
    
# Tutor Registration View

def tutor_register(request):

    if request.user.is_authenticated:
        messages.info(request, "You are already logged in.")
        return redirect('tutor_home')

    if request.method == 'POST':
        form = TutorRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            login(request, user)

            messages.success(
                request,
                "Your Tutor account has been created successfully!"
            )

            return redirect('tutor_home')

    else:
        form = TutorRegistrationForm()

    return render(request, 'tutor_register.html', {
        'form': form
    })


# Tutor Login View

def tutor_login(request):

    if request.user.is_authenticated:
        if request.user.role == User.Role.TUTOR:
            return redirect('tutor_home')

        messages.error(request, "You are logged in with a different account.")
        return redirect('tutor_login')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if user.role == User.Role.TUTOR:

                login(request, user)

                messages.success(
                    request,
                    "Welcome back to TeachMe!"
                )

                return redirect('tutor_home')

            messages.error(
                request,
                "This login page is for tutors only."
            )

        else:
            messages.error(
                request,
                "Incorrect username or password."
            )

    return render(request, 'tutor_login.html')


# Tutor Home View

@login_required(login_url='tutor_login')
def tutor_home(request):

    if request.user.role != User.Role.TUTOR:
        messages.error(
            request,
            "This page is for tutor accounts only."
        )
        return redirect('tutor_login')

    return render(request, 'tutor_home.html')



@login_required(login_url='tutor_login')
def tutor_dashboard(request):

    # Only tutors can access this dashboard
    if request.user.role != User.Role.TUTOR:
        messages.error(request, "This page is for tutor accounts only.")
        return redirect('tutor_login')

    # Get the logged-in tutor's profile
    try:
        tutor_profile = request.user.tutor_profile
    except TutorProfile.DoesNotExist:
        messages.error(request, "Please complete your tutor profile first.")
        return redirect('tutor_home')

    # Get all modules belonging to this tutor
    modules = Module.objects.filter(
        tutor=tutor_profile
    ).order_by('-created_at')

    return render(request, 'tutor_dashboard.html', {
        'modules': modules
    }) 
    
@login_required(login_url='tutor_login')
def tutor_module_management(request, module_id):

    # Only tutors can access this page
    if request.user.role != User.Role.TUTOR:
        messages.error(request, "This page is for tutor accounts only.")
        return redirect('tutor_login')

    # Get the logged-in tutor's profile
    try:
        tutor_profile = request.user.tutor_profile
    except TutorProfile.DoesNotExist:
        messages.error(request, "Please complete your tutor profile first.")
        return redirect('tutor_home')

    # Only allow the tutor to access their own module
    module = get_object_or_404(
        Module,
        id=module_id,
        tutor=tutor_profile
    )

    # Determine which section is selected
    section = request.GET.get('section', 'overview')

    valid_sections = [
        'overview',
        'students',
        'notes',
        'quizzes',
        'assignments',
        'announcements'
    ]

    if section not in valid_sections:
        section = 'overview'

    return render(request, 'tutor_module_management.html', {
        'module': module,
        'active_section': section
    })
    
@login_required(login_url='tutor_login')
def tutor_posts(request):

    if request.user.role != User.Role.TUTOR:
        messages.error(request, "This page is for tutor accounts only.")
        return redirect('tutor_login')

    posts = NewsArticle.objects.filter(
        author=request.user
    ).order_by('-created_at')

    return render(request, 'tutor_post.html', {
        'posts': posts
    })


@login_required(login_url='tutor_login')
def tutor_create_post(request):

    if request.user.role != User.Role.TUTOR:
        messages.error(request, "This page is for tutor accounts only.")
        return redirect('tutor_login')

    form = GuestPostForm(
        request.POST or None,
        request.FILES or None
    )

    if request.method == 'POST' and form.is_valid():

        post = form.save(commit=False)
        post.author = request.user

        action = request.POST.get('action', 'publish')

        if action == 'draft':
            post.is_published = False
            post.published_at = None
        else:
            post.is_published = True
            post.published_at = timezone.now()

        post.save()

        messages.success(request, "Your post has been saved successfully.")
        return redirect('tutor_posts')

    return render(request, 'tutor_create_post.html', {
        'form': form
    })
    
@login_required(login_url='tutor_login')
def tutor_profile(request):

    if request.user.role != User.Role.TUTOR:
        messages.error(request, "This page is for tutor accounts only.")
        return redirect('tutor_login')

    try:
        profile = request.user.tutor_profile
    except TutorProfile.DoesNotExist:
        messages.error(request, "Please complete your tutor profile first.")
        return redirect('tutor_home')

    modules = Module.objects.filter(
        tutor=profile
    ).order_by('-created_at')

    return render(request, 'tutor_profile.html', {
        'profile': profile,
        'modules': modules,
    })
    

@login_required(login_url='tutor_login')
def tutor_add_module(request):

    if request.user.role != User.Role.TUTOR:
        messages.error(request, "Only tutors can add modules.")
        return redirect('tutor_login')

    try:
        tutor_profile = request.user.tutor_profile
    except TutorProfile.DoesNotExist:
        messages.error(request, "Please complete your tutor profile first.")
        return redirect('tutor_home')

    if request.method == 'POST':
        form = ModuleForm(request.POST)

        if form.is_valid():
            module = form.save(commit=False)
            module.tutor = tutor_profile
            module.save()

            messages.success(request, "Module added successfully!")
            return redirect('tutor_profile')

    else:
        form = ModuleForm()

    return render(request, 'add_module.html', {
        'form': form
    })

@login_required(login_url='tutor_login')
def tutor_module_management(request, module_id):

    if request.user.role != User.Role.TUTOR:
        messages.error(request, "This page is for tutor accounts only.")
        return redirect('tutor_login')

    try:
        tutor_profile = request.user.tutor_profile
    except TutorProfile.DoesNotExist:
        messages.error(request, "Please complete your tutor profile first.")
        return redirect('tutor_home')

    module = get_object_or_404(
        Module,
        id=module_id,
        tutor=tutor_profile
    )

    section = request.GET.get('section', 'overview')

    valid_sections = [
        'overview',
        'students',
        'notes',
        'quizzes',
        'assignments',
        'announcements'
    ]

    if section not in valid_sections:
        section = 'overview'

    return render(request, 'tutor_module_management.html', {
        'module': module,
        'active_section': section
    })
    

@login_required(login_url='tutor_login')
def tutor_edit_module(request, module_id):

    if request.user.role != User.Role.TUTOR:
        messages.error(request, "Only tutors can edit modules.")
        return redirect('tutor_login')

    try:
        tutor_profile = request.user.tutor_profile
    except TutorProfile.DoesNotExist:
        messages.error(request, "Please complete your tutor profile first.")
        return redirect('tutor_home')

    module = get_object_or_404(
        Module,
        id=module_id,
        tutor=tutor_profile
    )

    if request.method == 'POST':
        form = ModuleForm(request.POST, instance=module)

        if form.is_valid():
            form.save()
            messages.success(request, "Module updated successfully!")
            return redirect('tutor_profile')

    else:
        form = ModuleForm(instance=module)

    return render(request, 'edit_module.html', {
        'form': form,
        'module': module
    })


@login_required(login_url='tutor_login')
def tutor_delete_module(request, module_id):

    if request.user.role != User.Role.TUTOR:
        messages.error(request, "Only tutors can delete modules.")
        return redirect('tutor_login')

    try:
        tutor_profile = request.user.tutor_profile
    except TutorProfile.DoesNotExist:
        messages.error(request, "Please complete your tutor profile first.")
        return redirect('tutor_home')

    module = get_object_or_404(
        Module,
        id=module_id,
        tutor=tutor_profile
    )

    if request.method == 'POST':
        module.delete()
        messages.success(request, "Module deleted successfully!")
        return redirect('tutor_profile')

    return render(request, 'delete_module.html', {
        'module': module
    })
