from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class User(AbstractUser):

    class Role(models.TextChoices):
        STUDENT = 'student', 'Student'
        TUTOR = 'tutor', 'Tutor'
        GUEST = 'guest', 'Guest'

    # Each user must have a unique email address
    email = models.EmailField(unique=True)

    # Identifies the type of account
    role = models.CharField(
        max_length=10,
        choices=Role.choices,
        default=Role.STUDENT
    )

    # Indicates whether the user has verified their email
    email_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.username} - {self.get_role_display()}"
    

class StudentProfile(models.Model):

    class StudyLevel(models.TextChoices):
        SECONDARY = 'secondary', 'Secondary School'
        CERTIFICATE = 'certificate', 'Certificate'
        DIPLOMA = 'diploma', 'Diploma'
        BACHELORS = 'bachelors', "Bachelor's Degree"
        HONOURS = 'honours', 'Honours'
        OTHER = 'other', 'Other'

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='student_profile'
    )

    full_name = models.CharField(max_length=150)

    phone_number = models.CharField(max_length=20)

    institution = models.CharField(max_length=150)

    study_level = models.CharField(
        max_length=30,
        choices=StudyLevel.choices
    )

    course = models.CharField(max_length=150)

    year_of_study = models.CharField(max_length=50)

    faculty = models.CharField(max_length=150)

    country = models.CharField(max_length=100)

    city = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
    

class TutorProfile(models.Model):

    class LessonFormat(models.TextChoices):
        ONLINE = 'online', 'Online'
        FACE_TO_FACE = 'face_to_face', 'Face-to-face'
        BOTH = 'both', 'Online and Face-to-face'

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='tutor_profile'
    )

    # Professional information
    phone_number = models.CharField(max_length=20, blank=True)

    professional_title = models.CharField(max_length=150, blank=True)

    profession = models.CharField(max_length=150, blank=True)

    current_organisation = models.CharField(max_length=150, blank=True)

    professional_summary = models.TextField(blank=True)

    # Location
    country = models.CharField(max_length=100, blank=True)

    city = models.CharField(max_length=100, blank=True)

    # Skills and experience
    skills = models.TextField(
        blank=True,
        help_text="Enter skills separated by commas."
    )

    years_of_experience = models.PositiveIntegerField(default=0)

    teaching_experience = models.TextField(blank=True)

    # Teaching information
    teaching_methodology = models.TextField(blank=True)

    teaching_languages = models.TextField(
        blank=True,
        help_text="Enter languages separated by commas."
    )

    teaching_levels = models.TextField(
        blank=True,
        help_text="Enter the levels you teach, separated by commas."
    )

    lesson_format = models.CharField(
        max_length=20,
        choices=LessonFormat.choices,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - Tutor Profile"
    



class Module(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'draft', 'Draft'
        PUBLISHED = 'published', 'Published'

    class LessonFormat(models.TextChoices):
        ONLINE = 'online', 'Online'
        FACE_TO_FACE = 'face_to_face', 'Face-to-face'
        BOTH = 'both', 'Both'

    tutor = models.ForeignKey(
        TutorProfile,
        on_delete=models.CASCADE,
        related_name='modules'
    )

    name = models.CharField(max_length=200)

    category = models.CharField(max_length=100)

    learning_outcomes = models.TextField()

    teaching_method = models.CharField(
        max_length=20,
        choices=LessonFormat.choices
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
