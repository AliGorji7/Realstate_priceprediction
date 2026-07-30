from django import forms 
class HouseForm(forms.form):
    Area = forms.IntegerField(max_value=1000)
    Room = forms.IntegerField(max_value=10)
    Warehouse = forms.BooleanField()
    Elevator = forms.BooleanField()
    Parking = forms.BooleanField()
    Town = forms.CharField()
    

