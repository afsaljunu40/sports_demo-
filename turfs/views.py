from django.shortcuts import render, redirect
from .models import Turf, Booking

# Page to show all turfs
def turf_list(request):
    turfs = Turf.objects.all()
    return render(request, 'turfs.html', {'turfs': turfs})

def book_turf(request, turf_id):
    if request.method == 'POST':
        date = request.POST.get('date')
        time = request.POST.get('time')

        # ❗ Check if empty
        if not date or not time:
            return redirect('/turf/')

        turf = Turf.objects.get(id=turf_id)

        Booking.objects.create(
            turf=turf,
            date=date,
            time=time
        )

    return redirect('turf_list')
