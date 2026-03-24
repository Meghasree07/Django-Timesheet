from django.shortcuts import render,redirect,get_object_or_404
from .forms import TimesheetForm
from .models import Timesheet

def create_entry(request):
    if request.method=='POST':
        form=TimesheetForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_entries')
    else:
        form=TimesheetForm()
    return render(request,'timetask/add.html',{'form':form})

def list_entries(request):
    entries = Timesheet.objects.all()
    return render(request, 'timetask/list.html', {'entries': entries})

def update_entry(request, id):
    entry = get_object_or_404(Timesheet, id=id)

    if request.method == 'POST':
        form = TimesheetForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            return redirect('list_entries')
    else:
        form = TimesheetForm(instance=entry)

    return render(request, 'timetask/edit.html', {'form': form})

def delete_entry(request, id):
    entry = get_object_or_404(Timesheet, id=id)

    if request.method == 'POST':
        entry.delete()
        return redirect('list_entries')

    return render(request, 'timetask/delete.html', {'entry': entry})