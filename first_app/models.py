from django.db import models


class StudentModel(models.Model):
      id=models.IntegerField(primary_key=True)
      name=models.CharField(max_length=15)
      Father_name=models.CharField(max_length=15)
      address=models.TextField()
      email = models.EmailField()
      age = models.IntegerField()
      CHOICES=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')]
      gender = models.CharField(max_length=10, choices=CHOICES)
      date_of_birth = models.DateField()

      def __str__(self):
            return f"Name : {self.name}"