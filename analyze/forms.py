from django import forms

class UploadFileForm(forms.Form):
    file = forms.FileField(label="Оберіть CSV файл")

