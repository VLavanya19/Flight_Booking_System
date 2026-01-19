from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.db import transaction
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm

from .models import (
    avaliable_flight_model,
    passenger_details_model,
    historymodel,
    Seat
)

# ---------------- HOME / SEARCH ----------------
def home(request):
    if 'a' in request.GET and 'b' in request.GET:
        a = request.GET.get('a')
        b = request.GET.get('b')
        flights = avaliable_flight_model.objects.filter(
            Q(departure__icontains=a) &
            Q(destination__icontains=b)
        )
    else:
        flights = avaliable_flight_model.objects.all()

    return render(request, 'home.html', {'data': flights})


# ---------------- SEAT SELECTION ----------------
@transaction.atomic
def seat_selection(request, pk):
    flight = get_object_or_404(avaliable_flight_model, id=pk)
    seats = Seat.objects.select_for_update().filter(flight=flight)

    if request.method == "POST":
        seat_no = request.POST.get("seat")

        if not seat_no:
            return render(request, 'seat_select.html', {
                'flight': flight,
                'seats': seats,
                'error': 'Please select a seat'
            })

        seat = get_object_or_404(
            Seat,
            flight=flight,
            seat_number=seat_no
        )

        if seat.is_booked:
            return render(request, 'seat_select.html', {
                'flight': flight,
                'seats': seats,
                'error': 'Seat already booked'
            })

        seat.is_booked = True
        seat.save()

        return redirect('booknow', pk=flight.id, seat=seat_no)

    return render(request, 'seat_select.html', {
        'flight': flight,
        'seats': seats
    })


# ---------------- BOOK NOW ----------------
def booknow(request, pk, seat):
    flight = get_object_or_404(avaliable_flight_model, id=pk)

    if request.method == 'POST':
        seat_class = request.POST.get('seat_class_attr')

        price = flight.price
        if seat_class == "Business":
            price += 2000

        booking = passenger_details_model.objects.create(
            flight=flight,
            your_name=request.POST.get('name_attr'),
            email=request.POST.get('email_attr'),
            adhar_number=request.POST.get('adhar_attr'),
            phone_number=request.POST.get('number_attr'),
            age=request.POST.get('age_attr'),
            seat_class=seat_class,
            seat_number=seat
        )

        return render(request, 'booking_success.html', {
            'booking': booking,
            'flight': flight,
            'price': price
        })

    return render(request, 'booknow.html', {
        'flight': flight,
        'seat': seat
    })


# ---------------- BOOKINGS ----------------
def booking(request):
    return render(request, 'booking.html', {
        'data': passenger_details_model.objects.all()
    })


# ---------------- DELETE (RELEASE SEAT) ----------------
def delete(request, pk):
    data_delete = get_object_or_404(passenger_details_model, id=pk)

    # RELEASE SEAT (for this flight only)
    seat = Seat.objects.filter(
        flight=data_delete.flight,
        seat_number=data_delete.seat_number
    ).first()

    if seat:
        seat.is_booked = False
        seat.save()

    # MOVE TO HISTORY (PASS flight also!)
    historymodel.objects.create(
        flight=data_delete.flight,   
        your_name=data_delete.your_name,
        email=data_delete.email,
        adhar_number=data_delete.adhar_number,
        phone_number=data_delete.phone_number,
        age=data_delete.age,
        seat_class=data_delete.seat_class,
        seat_number=data_delete.seat_number
    )

    data_delete.delete()
    return redirect('booking')



# ---------------- HISTORY ----------------
def history(request):
    return render(request, 'history.html', {
        'data': historymodel.objects.all()
    })


# ---------------- DELETE ALL ----------------
def deleteall(request):
    Seat.objects.update(is_booked=False)
    passenger_details_model.objects.all().delete()
    historymodel.objects.all().delete()
    return redirect('home')


# ---------------- PDF TICKET DOWNLOAD (REAL PDF) ----------------
def download_ticket_pdf(request, pk):
    booking = get_object_or_404(passenger_details_model, id=pk)
    flight = booking.flight

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename=Ticket_{booking.id}.pdf'

    pdf = canvas.Canvas(response, pagesize=A4)
    width, height = A4

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(3 * cm, height - 2 * cm, "✈ Flight Ticket")

    pdf.setFont("Helvetica", 11)
    y = height - 4 * cm

    pdf.drawString(3 * cm, y, f"Passenger Name: {booking.your_name}")
    y -= 1 * cm
    pdf.drawString(3 * cm, y, f"Email: {booking.email}")
    y -= 1 * cm
    pdf.drawString(3 * cm, y, f"Phone: {booking.phone_number}")
    y -= 1 * cm
    pdf.drawString(3 * cm, y, f"Age: {booking.age}")

    y -= 2 * cm
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(3 * cm, y, "Flight Details")

    pdf.setFont("Helvetica", 11)
    y -= 1 * cm
    pdf.drawString(3 * cm, y, f"Flight: {flight.flight_name}")
    y -= 1 * cm
    pdf.drawString(3 * cm, y, f"From: {flight.departure}")
    y -= 1 * cm
    pdf.drawString(3 * cm, y, f"To: {flight.destination}")
    y -= 1 * cm
    pdf.drawString(3 * cm, y, f"Date: {flight.date}")
    y -= 1 * cm
    pdf.drawString(3 * cm, y, f"Time: {flight.time}")

    y -= 2 * cm
    pdf.drawString(3 * cm, y, f"Seat Number: {booking.seat_number}")
    y -= 1 * cm
    pdf.drawString(3 * cm, y, f"Seat Class: {booking.seat_class}")

    pdf.setFont("Helvetica-Oblique", 10)
    pdf.drawString(3 * cm, 2 * cm, "Thank you for booking with Flight Booking System")

    pdf.showPage()
    pdf.save()

    return response


# ---------------- CONTACT ----------------
def contactus(request):
    return render(request, 'contactus.html')
# ---------------- UPDATE ----------------
def update(request, pk):
    booking = get_object_or_404(passenger_details_model, id=pk)

    if request.method == 'POST':
        booking.your_name = request.POST.get('name_attr')
        booking.email = request.POST.get('email_attr')
        booking.adhar_number = request.POST.get('adhar_attr')
        booking.phone_number = request.POST.get('number_attr')
        booking.age = request.POST.get('age_attr')
        booking.seat_class = request.POST.get('seat_class_attr')
        booking.save()
        return redirect('booking')

    return render(request, 'update.html', {'update': booking})

# ---------------- RESTORE (FROM HISTORY) ----------------
def restore(request, pk):
    h = get_object_or_404(historymodel, id=pk)

    booking = passenger_details_model.objects.create(
        flight=h.flight,
        your_name=h.your_name,
        email=h.email,
        adhar_number=h.adhar_number,
        phone_number=h.phone_number,
        age=h.age,
        seat_class=h.seat_class,
        seat_number=h.seat_number
    )

    # Re-lock seat
    seat = Seat.objects.filter(
        flight=h.flight,
        seat_number=h.seat_number
    ).first()

    if seat:
        seat.is_booked = True
        seat.save()

    h.delete()
    return redirect('booking')

# ---------------- RESTORE ALL (FROM HISTORY) ----------------
def restoreall(request):
    history_data = historymodel.objects.all()

    for h in history_data:
        passenger_details_model.objects.create(
            flight=h.flight,
            your_name=h.your_name,
            email=h.email,
            adhar_number=h.adhar_number,
            phone_number=h.phone_number,
            age=h.age,
            seat_class=h.seat_class,
            seat_number=h.seat_number
        )

        # Re-lock seat
        Seat.objects.filter(
            flight=h.flight,
            seat_number=h.seat_number
        ).update(is_booked=True)

    history_data.delete()
    return redirect('booking')

def aboutus(request):
    return render(request, 'about.html')

@login_required
def profile(request):
    return render(request, 'profile.html')
