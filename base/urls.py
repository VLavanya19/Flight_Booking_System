from django.urls import path
from . import views

urlpatterns = [

    # ---------------- HOME / SEARCH ----------------
    path('', views.home, name='home'),          # root
    path('home/', views.home, name='home'),

    # ---------------- SEAT SELECTION ----------------
    path('seat/<int:pk>/', views.seat_selection, name='seat_selection'),

    # ---------------- BOOKING ----------------
    path('book/<int:pk>/<str:seat>/', views.booknow, name='booknow'),
    path('booking/', views.booking, name='booking'),

    # ---------------- UPDATE / DELETE ----------------
    path('update/<int:pk>/', views.update, name='update'),
    path('delete/<int:pk>/', views.delete, name='delete'),

    # ---------------- HISTORY ----------------
    path('history/', views.history, name='history'),
    path('restore/<int:pk>/', views.restore, name='restore'),
    path('restoreall/', views.restoreall, name='restoreall'),
    path('deleteall/', views.deleteall, name='deleteall'),

    # ---------------- STATIC PAGES ----------------
    path('contactus/', views.contactus, name='contactus'),
    path('aboutus/', views.aboutus, name='about'),
    path('profile/', views.profile, name='profile'),

    # ---------------- TICKET PDF ----------------
    path('ticket/pdf/<int:pk>/', views.download_ticket_pdf, name='ticket_pdf'),
]
