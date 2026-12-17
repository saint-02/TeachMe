from django import forms
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction

from .models import User, StudentProfile, TutorProfile, Module
from core.models import NewsArticle




class StudentRegistrationForm(forms.Form):

    # Personal information
    full_name = forms.CharField(max_length=150)
    email = forms.EmailField()
    phone = forms.CharField(max_length=20)
    country_code = forms.CharField(max_length=5)

    # Academic information
    institution = forms.CharField(max_length=150)

    study_level = forms.ChoiceField(
        choices=StudentProfile.StudyLevel.choices
    )

    course = forms.CharField(max_length=150)
    year_of_study = forms.CharField(max_length=50)
    faculty = forms.CharField(max_length=150, required=False)

    # Location
    country = forms.CharField(max_length=100)
    city = forms.CharField(max_length=100)

    # Login information
    username = forms.CharField(max_length=150)
    password = forms.CharField(
        widget=forms.PasswordInput
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput
    )

    def clean_username(self):
        username = self.cleaned_data['username']

        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError(
                "This username is already taken."
            )

        return username

    def clean_email(self):
        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email already exists."
            )

        return email

    def clean_password(self):
        password = self.cleaned_data['password']
        validate_password(password)
        return password

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password:
            if password != confirm_password:
                self.add_error(
                    'confirm_password',
                    "The passwords do not match."
                )

        return cleaned_data
    
#guest Registration form



class GuestRegistrationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'placeholder': 'Enter your email address'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.Role.GUEST

        if commit:
            user.save()

        return user

#Guest post form
class GuestPostForm(forms.ModelForm):
    class Meta:
        model = NewsArticle
        fields = ['title', 'category', 'content', 'image']

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter your article title'
            }),
            'content': forms.Textarea(attrs={
                'placeholder': 'Write your article here...',
                'rows': 8
            }),
        }
        

# Tutor Registration Form

class TutorRegistrationForm(forms.Form):

    # Account information
    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150)
    username = forms.CharField(max_length=150)
    email = forms.EmailField()

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput
    )

    # Professional information
    phone_number = forms.CharField(max_length=20)
    professional_title = forms.CharField(max_length=150)
    profession = forms.CharField(max_length=150)
    current_organisation = forms.CharField(
        max_length=150,
        required=False
    )

    professional_summary = forms.CharField(
        widget=forms.Textarea,
        required=False
    )

    # Location
    country = forms.CharField(max_length=100)
    city = forms.CharField(max_length=100)

    # Skills and experience
    skills = forms.CharField(
        widget=forms.Textarea,
        help_text="Separate your skills with commas."
    )

    years_of_experience = forms.IntegerField(
        min_value=0,
        initial=0
    )

    teaching_experience = forms.CharField(
        widget=forms.Textarea,
        required=False
    )

    # Teaching information
    teaching_methodology = forms.CharField(
        widget=forms.Textarea,
        required=False
    )

    teaching_languages = forms.CharField(
        help_text="Example: English, Oshiwambo, Afrikaans"
    )

    teaching_levels = forms.CharField(
        help_text="Example: Secondary, Diploma, Undergraduate"
    )

    lesson_format = forms.ChoiceField(
        choices=TutorProfile.LessonFormat.choices,
        required=False
    )

    # Validate username
    def clean_username(self):
        username = self.cleaned_data['username']

        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError(
                "This username is already taken."
            )

        return username

    # Validate email
    def clean_email(self):
        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email already exists."
            )

        return email

    # Validate password
    def clean_password(self):
        password = self.cleaned_data['password']
        validate_password(password)
        return password

    # Confirm passwords
    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password:
            if password != confirm_password:
                self.add_error(
                    'confirm_password',
                    "The passwords do not match."
                )

        return cleaned_data

    # Save tutor account and professional profile
    @transaction.atomic
    def save(self):

        data = self.cleaned_data

        user = User.objects.create_user(
            username=data['username'],
            email=data['email'],
            password=data['password'],
            first_name=data['first_name'],
            last_name=data['last_name'],
            role=User.Role.TUTOR
        )

        TutorProfile.objects.create(
            user=user,
            phone_number=data['phone_number'],
            professional_title=data['professional_title'],
            profession=data['profession'],
            current_organisation=data['current_organisation'],
            professional_summary=data['professional_summary'],
            country=data['country'],
            city=data['city'],
            skills=data['skills'],
            years_of_experience=data['years_of_experience'],
            teaching_experience=data['teaching_experience'],
            teaching_methodology=data['teaching_methodology'],
            teaching_languages=data['teaching_languages'],
            teaching_levels=data['teaching_levels'],
            lesson_format=data['lesson_format']
        )

        return user
    

# Tutor Module Form

class ModuleForm(forms.ModelForm):

    class Meta:
        model = Module

        fields = [
            'name',
            'category',
            'learning_outcomes',
            'teaching_method',
            'price'
        ]

        labels = {
            'name': 'Module Name',
            'category': 'Category',
            'learning_outcomes': 'Learning Outcomes',
            'teaching_method': 'Lesson Format',
            'price': 'Price'
        }

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'e.g. Introduction to Programming'
            }),

            'category': forms.TextInput(attrs={
                'placeholder': 'e.g. Computer Science'
            }),

            'learning_outcomes': forms.Textarea(attrs={
                'placeholder': 'Explain what students will learn...',
                'rows': 5
            }),

            'teaching_method': forms.Select(),

            'price': forms.NumberInput(attrs={
                'placeholder': 'Enter module price',
                'min': '0',
                'step': '0.01'
            }),
        }

