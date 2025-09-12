from django.contrib.auth.forms import AuthenticationForm
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit

class CustomLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        self.helper = FormHelper()
        self.helper.label_class = 'block text-sm font-medium text-stone-900 dark:text-stone-50 mb-2'
        
        self.helper.form_method = 'post'
        self.helper.form_class = 'flex flex-col'
        
        self.fields['username'].label = "Nombre de usuario"
        self.fields['password'].label = "Contraseña"
        
        self.fields['username'].widget.attrs.update({
            'class': 'block w-full rounded-md border-0 py-1.5 text-stone-900 shadow-sm ring-1 ring-inset ring-stone-300 placeholder:text-stone-400 focus:ring-2 focus:ring-inset focus:ring-amber-600 dark:bg-stone-800 dark:text-stone-50 dark:ring-stone-600 dark:placeholder:text-stone-500'
        })
        
        self.fields['password'].widget.attrs.update({
            'class': 'block w-full rounded-md border-0 py-1.5 text-stone-900 shadow-sm ring-1 ring-inset ring-stone-300 placeholder:text-stone-400 focus:ring-2 focus:ring-inset focus:ring-amber-600 dark:bg-stone-800 dark:text-stone-50 dark:ring-stone-600 dark:placeholder:text-stone-500'
        })

        self.helper.add_input(Submit('submit', 'Login', css_class="rounded-sm border border-amber-600 bg-amber-600 px-12 py-3 text-sm font-medium text-white hover:bg-transparent hover:text-amber-600 focus:ring-1 focus:outline-hidden w-full")) 