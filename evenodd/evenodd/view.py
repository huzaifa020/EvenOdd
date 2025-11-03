from django.shortcuts import render
from django.shortcuts import render
#even or odd program function
def evenodd(request):
    context = {}
    
    if request.method == 'POST':
        # Get the number from input
        number_str = request.POST.get('number')
        
        try:
            number = int(number_str)
            
            # Even/Odd number
            if number % 2 == 0:
                message = f"{number} is an EVEN number."
            else:
                message = f"{number} is an ODD number."
            context['result_message'] = message
        except (ValueError, TypeError):
            context['result_message'] = "Please enter a valid whole number."
    return render(request, 'evenodd.html', context) 
