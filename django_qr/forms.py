from django import forms
from django.core.validators import URLValidator

class QRCodeForm(forms.Form):
    # Restaurant Information
    restaurant_name = forms.CharField(
        label='Restaurant Name',
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': 'Enter restaurant name',
            'autofocus': 'autofocus'
        }),
        help_text='Enter the name of your restaurant (max 100 characters)'
    )
    
    # URL Field
    url = forms.URLField(
        label='Website URL',
        required=True,
        validators=[URLValidator()],
        widget=forms.URLInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': 'https://your-restaurant.com',
            'type': 'url'
        }),
        help_text='Enter your restaurant website URL'
    )
    
    # Data field
    data = forms.CharField(
        label='Additional Information',
        max_length=500,
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4,
            'placeholder': 'Special offers, menu highlights, contact information, or any other details...'
        }),
        help_text='Optional: Additional information to encode in QR code'
    )
    
    # QR Code appearance options
    size = forms.ChoiceField(
        label='QR Code Size',
        choices=[
            ('small', 'Small (250x250)'),
            ('medium', 'Medium (350x350)'),
            ('large', 'Large (450x450)'),
        ],
        initial='medium',
        widget=forms.Select(attrs={
            'class': 'form-select form-select-lg',
        }),
        help_text='Select the size of your QR code'
    )
    
    foreground_color = forms.CharField(
        label='QR Code Color',
        max_length=7,
        required=False,
        initial='#000000',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'type': 'color',
            'style': 'height: 45px; width: 100%; padding: 5px; cursor: pointer;'
        }),
        help_text='Choose a color for your QR code'
    )
    
    # New field for background color
    background_color = forms.CharField(
        label='Background Color',
        max_length=7,
        required=False,
        initial='#FFFFFF',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'type': 'color',
            'style': 'height: 45px; width: 100%; padding: 5px; cursor: pointer;'
        }),
        help_text='Choose background color for your QR code'
    )
    
    # Simplified validation
    def clean_restaurant_name(self):
        name = self.cleaned_data['restaurant_name']
        if len(name.strip()) < 2:
            raise forms.ValidationError("Restaurant name must be at least 2 characters long")
        return name.strip()
    
    def clean_data(self):
        data = self.cleaned_data['data']
        return ' '.join(data.split()) if data else ''
    
    def clean_foreground_color(self):
        color = self.cleaned_data['foreground_color']
        if not color.startswith('#'):
            return '#000000'
        return color
    
    def clean_background_color(self):
        color = self.cleaned_data['background_color']
        if not color.startswith('#'):
            return '#FFFFFF'
        return color