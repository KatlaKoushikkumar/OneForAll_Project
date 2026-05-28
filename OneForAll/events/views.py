from django.shortcuts import render, redirect
from .models import Event
from django.contrib.auth.decorators import login_required


@login_required
def event_list(request):

    events = Event.objects.all().order_by('event_date')

    context = {
        'events': events
    }

    return render(
        request,
        'events/event_list.html',
        context
    )


@login_required
def create_event(request):

    if request.method == 'POST':

        title = request.POST.get('title')

        description = request.POST.get('description')

        event_date = request.POST.get('event_date')

        location = request.POST.get('location')

        image = request.FILES.get('image')

        Event.objects.create(
            title=title,
            description=description,
            event_date=event_date,
            location=location,
            image=image,
            created_by=request.user
        )

        return redirect('event_list')

    return render(
        request,
        'events/create_event.html'
    )