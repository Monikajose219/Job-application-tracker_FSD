from django.db.models import Q
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import JobApplication
from .forms import JobApplicationForm


# READ - Display all job applications


@login_required
def dashboard(request):

    all_applications = JobApplication.objects.filter(
        user=request.user
    )

    # Dashboard statistics
    total = all_applications.count()
    applied = all_applications.filter(status='Applied').count()
    interviews = all_applications.filter(status='Interview').count()
    selected = all_applications.filter(status='Selected').count()
    rejected = all_applications.filter(status='Rejected').count()

    # Search and filter
    search_query = request.GET.get('search', '').strip()
    status_filter = request.GET.get('status', '')

    applications = all_applications

    if search_query:
        applications = applications.filter(
            Q(company_name__icontains=search_query) |
            Q(job_title__icontains=search_query) |
            Q(location__icontains=search_query)
        )

    if status_filter:
        applications = applications.filter(
            status=status_filter
        )

    applications = applications.order_by('-applied_date')

    context = {
        'applications': applications,
        'total': total,
        'applied': applied,
        'interviews': interviews,
        'selected': selected,
        'rejected': rejected,
        'search_query': search_query,
        'status_filter': status_filter,
    }

    return render(request, 'jobs/dashboard.html', context)




# CREATE - Add a new job application

@login_required(login_url='/login/')
def add_job(request):

    if request.method == 'POST':
        form = JobApplicationForm(request.POST)

        if form.is_valid():
            job = form.save(commit=False)
            job.user = request.user
            job.save()

            return redirect('dashboard')

    else:
        form = JobApplicationForm()

    return render(request, 'jobs/job_form.html', {
        'form': form,
        'title': 'Add Job Application'
    })


# UPDATE - Edit an existing job application

@login_required(login_url='/login/')
def edit_job(request, pk):

    job = get_object_or_404(
        JobApplication,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        form = JobApplicationForm(
            request.POST,
            instance=job
        )

        if form.is_valid():
            form.save()
            return redirect('dashboard')

    else:
        form = JobApplicationForm(instance=job)

    return render(request, 'jobs/job_form.html', {
        'form': form,
        'title': 'Edit Job Application'
    })


# DELETE - Remove a job application

@login_required(login_url='/login/')
def delete_job(request, pk):

    job = get_object_or_404(
        JobApplication,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        job.delete()
        return redirect('dashboard')

    return render(request, 'jobs/delete_job.html', {
        'job': job
    })



# USER REGISTRATION

def register_user(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()

            login(request, user)

            return redirect('dashboard')

    else:
        form = UserCreationForm()

    return render(request, 'jobs/register.html', {
        'form': form
    })
