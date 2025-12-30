from django.db import models

# Create your models here.
class Meal(models.Model):
    MEAL_TYPES=[('Breakfast','Breakfast'), 
                ('Lunch','Lunch'),
                ('Snacks','Snacks'), 
                ('Dinner','Dinner')
                ]
    title=models.CharField(max_length=100)
    meal_type=models.CharField(max_length=50,choices=MEAL_TYPES)
    date=models.DateField()
    def __str__(self):
        return self.title
    
class Ingredient(models.Model):
    meal=models.ForeignKey(Meal,related_name="ingredients",on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    quantity=models.CharField(max_length=50)
    calories=models.IntegerField(default=0)

    def __str__(self):
        return self.name