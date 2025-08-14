from django.shortcuts import render, get_object_or_404
from .models import Movie, Show, Seat
from django.contrib.auth.decorators import login_required

def home(request):
    movies = Movie.objects.all()
    return render(request, 'core/home.html', {'movies': movies})

def movie_detail(request, id):
    movie = get_object_or_404(Movie, pk=id)
    shows = Show.objects.filter(movie=movie)
    return render(request, 'core/movie_detail.html', {'movie': movie, 'shows': shows})

@login_required
def book_seat(request, show_id):
    show = get_object_or_404(Show, pk=show_id)
    seats = Seat.objects.filter(show=show)

    if request.method == 'POST':
        seat_id = request.POST.get('seat_id')
        seat = Seat.objects.get(id=seat_id)
        if not seat.is_booked:
            seat.is_booked = True
            seat.save()
            from .models import Booking
            Booking.objects.create(user=request.user, show=show, seat=seat)

    return render(request, 'core/book_seat.html', {'show': show, 'seats': seats})
