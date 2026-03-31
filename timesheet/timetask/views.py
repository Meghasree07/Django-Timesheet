from django.shortcuts import render,redirect,get_object_or_404
from django.http import JsonResponse
from .forms import TimesheetForm
from .models import Timesheet
from .models import Module,Task

def create_entry(request):
    if request.method=="POST":
        form=TimesheetForm(request.POST)
        if form.is_valid():
            form.save()
            return JsonResponse({'status':'success'})
        else:
            return JsonResponse({'status':'error','errors':form.errors})
    form=TimesheetForm()
    return render(request,'timetask/add.html',{'form':form})

def list_entries(request):
    entries = Timesheet.objects.all()
    return render(request, 'timetask/list.html', {'entries': entries})

def update_entry(request, id):
    entry = Timesheet.objects.get(id=id)

    if request.method == "POST":
        form = TimesheetForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            return JsonResponse({'status':'success'})
        else:
            return JsonResponse({'status':'error','errors':form.errors})
    
    form=TimesheetForm(instance=entry)
    return render(request,'timetask/edit.html',{'form':form})

def delete_entry(request, id):
    entry = get_object_or_404(Timesheet, id=id)

    if request.method == 'POST':
        entry.delete()
        return JsonResponse({'status':'success'})

    return render(request, 'timetask/delete.html', {'entry': entry})

def load_modules(request):
    project_id=request.GET.get('project_id')
    modules=Module.objects.filter(project_id=project_id).values('id','name')
    return JsonResponse(list(modules),safe=False)

def load_tasks(request):
    module_id=request.GET.get('module_id')
    tasks=Task.objects.filter(module_id=module_id).values('id','name')
    return JsonResponse(list(tasks),safe=False)