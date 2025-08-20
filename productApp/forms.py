from django import forms
from django.core import validators

class UserRegistrationForm(forms.Form):
    GENDER = [('male', 'MALE'), ('female', 'FEMALE')]
    EDUCATION = [('10', 10), ('12', 12)]
    firstName = forms.CharField(widget=forms.TextInput,required=False, validators=[validators.MinLengthValidator(5), validators.MaxLengthValidator(10)])
    lastName = forms.CharField()
    email = forms.CharField()
    gender = forms.CharField(widget=forms.Select(choices=GENDER))
    education = forms.CharField(widget=forms.RadioSelect(choices=EDUCATION))
    password = forms.CharField(widget=forms.PasswordInput)
    
    
    '''
    def clean_firstName(self):
        inputfirstname = self.cleaned_data['firstName']
        if len(inputfirstname) >20:
            raise forms.ValidationError("The name should be less than 20 character")
    
        return inputfirstname
    
    def clean_email(self):
        import re
        inputEmail = self.cleaned_data['email']
        if inputEmail.find('@')==-1:
        # if not re.search('@',inputEmail):
            print('ihhhh')
            raise forms.ValidationError("Email must contains @")
        
        return inputEmail
    '''