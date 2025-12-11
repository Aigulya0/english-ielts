from django.db import models

class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    students = models.ManyToManyField(Student, blank=True)

    def __str__(self):
        return self.name

class IELTSProgress(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    listening = models.IntegerField(default=0)
    reading = models.IntegerField(default=0)
    writing = models.IntegerField(default=0)
    speaking = models.IntegerField(default=0)

    def average_score(self):
        return (self.listening + self.reading + self.writing + self.speaking) / 4
