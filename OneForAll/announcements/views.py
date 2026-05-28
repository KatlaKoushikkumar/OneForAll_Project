from django.shortcuts import render, redirect
from .models import Announcement
from django.contrib.auth.decorators import login_required


@login_required
def announcement_list(request):

    announcements = Announcement.objects.all().order_by('-created_at')

    context = {
        'announcements': announcements
    }

    return render(
        request,
        'announcements/announcement_list.html',
        context
    )


@login_required
def create_announcement(request):

    if request.method == 'POST':

        title = request.POST.get('title')

        description = request.POST.get('description')

        file = request.FILES.get('file')

        Announcement.objects.create(
            title=title,
            description=description,
            file=file,
            created_by=request.user
        )

        return redirect('announcement_list')

    return render(
        request,
        'announcements/create_announcement.html'
    )