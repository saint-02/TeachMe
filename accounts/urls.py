
from django.urls import path
from . import views

urlpatterns = [
    path(
        'verify-email/<uidb64>/<token>/',
        views.verify_email,
        name='verify_email'
    ),
    
    path(
        'student-login/',
        views.student_login,
        name='student_login'
    ),
    
    path(
        'student_dashboard/',
        views.student_dashboard,
        name='student_dashboard'
    ),
    
    path(
        'student-home/',
        views.student_home,
        name='student_home'
    ),
    
    path('student-profile/', views.student_profile, name='student_profile'),
    
    
    path('guest-register/', views.guest_register, name='guest_register'),
    path('guest-login/', views.guest_login, name='guest_login'),
    path('guest-logout/', views.guest_logout, name='guest_logout'),
    path('guest-posts/', views.guest_posts, name='guest_posts'),
    path('guest-home/', views.guest_home, name='guest_home'),
    path('guest-news/', views.guest_news, name='guest_news'),
    
    path('guest-profile/', views.guest_profile, name='guest_profile'),
    
    path('guest-create-post/', views.guest_create_post, name='guest_post'),
    
    path('guest-edit-post/<int:post_id>/', views.guest_edit_post, name='guest_Edit_post'),
    path('guest-delete-post/<int:post_id>/',views.guest_delete_post, name='guest_delete_post'),
    
    #tutor url
    path('tutor-register/',views.tutor_register, name='tutor_register'),
    path('tutor-login/',views.tutor_login,name='tutor_login'),
    
    path('tutor-home/',views.tutor_home,name='tutor_home'),
    
    #tutor dashboard
    path(
    'tutor-dashboard/',views.tutor_dashboard,name='tutor_dashboard'),
    
    path('tutor-posts/',views.tutor_posts,name='tutor_posts'),

    path('tutor-create-post/',views.tutor_create_post,name='tutor_create_post'),
    
    path('tutor-profile/',views.tutor_profile,name='tutor_profile'),
    
    path('tutor-add-module/',views.tutor_add_module,name='tutor_add_module'),
    
    path(
        'tutor-dashboard/module/<int:module_id>/',
        views.tutor_module_management,
        name='tutor_module_management'
    ),
    
    path(
        'tutor-module/<int:module_id>/edit/',
        views.tutor_edit_module,
        name='tutor_edit_module'
    ),

    path(
        'tutor-module/<int:module_id>/delete/',
        views.tutor_delete_module,
        name='tutor_delete_module'
    ),

    
    
    
    
]
