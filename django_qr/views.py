from django.shortcuts import render
from .forms import QRCodeForm
import qrcode
from PIL import Image
import io
import base64
import json
from urllib.parse import quote

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple"""
    hex_color = hex_color.lstrip('#')
    if len(hex_color) == 3:
        hex_color = ''.join([c*2 for c in hex_color])
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def generate_qr_code(request):
    qr_image_base64 = None
    
    if request.method == 'POST':
        form = QRCodeForm(request.POST)
        if form.is_valid():   
            # Get form data
            restaurant_name = form.cleaned_data['restaurant_name']
            url = form.cleaned_data['url']
            additional_data = form.cleaned_data['data']
            size = form.cleaned_data['size']
            foreground_color = form.cleaned_data['foreground_color']
            background_color = form.cleaned_data['background_color']
            
            # OPTION 1: Simple URL only (direct link)
            # qr_content = url
            
            # OPTION 2: URL with restaurant name as query parameter
            # This will open the URL directly when scanned
            encoded_name = quote(restaurant_name)
            qr_content = url
            
            # OPTION 3: Create a vCard-like structure that smartphones can parse
            # qr_content = f"MECARD:N:{restaurant_name};URL:{url};NOTE:{additional_data if additional_data else 'Restaurant QR Code'};"
            
            # Determine box size based on selected size
            size_map = {
                'small': 8,
                'medium': 12,
                'large': 16
            }
            
            # Generate QR code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=size_map.get(size, 12),
                border=4,
            )
            
            qr.add_data(qr_content)
            qr.make(fit=True)
            
            # Convert hex colors to RGB
            fill_color = hex_to_rgb(foreground_color)
            back_color = hex_to_rgb(background_color)
            
            # Create QR code image
            img = qr.make_image(fill_color=fill_color, back_color=back_color)
            
            # Convert to base64 for display
            buffered = io.BytesIO()
            img.save(buffered, format="PNG")
            qr_image_base64 = base64.b64encode(buffered.getvalue()).decode()
            
            context = {
                'form': form,
                'qr_image': qr_image_base64,
                'restaurant_name': restaurant_name,
                'url': url,
                'show_result': True,
                'qr_content': qr_content  # For debugging
            }
            return render(request, 'generate_qr_code.html', context)
    else:
        form = QRCodeForm()
    
    context = {
        'form': form,
        'show_result': False
    }
    return render(request, 'generate_qr_code.html', context)