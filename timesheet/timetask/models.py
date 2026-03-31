from django.db import models

class Project(models.Model):
    name=models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Module(models.Model):
    name=models.CharField(max_length=100)
    project=models.ForeignKey(Project,on_delete=models.CASCADE)

    def __str__(self):
        return self.name
    
class Task(models.Model):
    name=models.CharField(max_length=100)
    module=models.ForeignKey(Module,on_delete=models.CASCADE)
    def __str__(self):
        return self.name

class Timesheet(models.Model):
    entry_date=models.DateField()
    project=models.ForeignKey(Project,on_delete=models.CASCADE)
    module=models.ForeignKey(Module,on_delete=models.CASCADE)
    task=models.ForeignKey(Task,on_delete=models.CASCADE)
    hours=models.DecimalField(max_digits=5,decimal_places=2)
    description=models.TextField()

    def __str__(self):
      return f"{self.project} | {self.task} | {self.entry_date}"