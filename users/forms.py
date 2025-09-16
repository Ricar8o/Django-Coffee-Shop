from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit
from django.utils.safestring import mark_safe

class CustomLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        self.helper = FormHelper()
        self.helper.label_class = 'block text-sm font-medium text-stone-900 dark:text-stone-50 mb-2'
        
        self.helper.form_method = 'post'
        self.helper.form_class = 'flex flex-col'
        
        self.fields['username'].label = "Nombre de usuario"
        self.fields['password'].label = "Contraseña"

        field_classes = 'block w-full rounded-md border-0 py-1.5 text-stone-900 shadow-sm ring-1 ring-inset ring-stone-300 placeholder:text-stone-400 focus:ring-2 focus:ring-inset focus:ring-amber-600 dark:bg-stone-800 dark:text-stone-50 dark:ring-stone-600 dark:placeholder:text-stone-500'
        
        self.fields['username'].widget.attrs.update({
            'class': field_classes
        })
        
        self.fields['password'].widget.attrs.update({
            'class': field_classes
        })

        button_classes = "rounded-sm border border-amber-600 bg-amber-600 px-12 py-3 text-sm font-medium text-white hover:bg-transparent hover:text-amber-600 focus:ring-1 focus:outline-hidden w-full my-2"

        self.helper.add_input(Submit('submit', 'Iniciar Sesión', css_class=button_classes)) 

class CustomRegisterForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.helper = FormHelper()
        self.helper.label_class = 'block text-sm font-medium text-stone-900 dark:text-stone-50 mb-2'
        self.helper.form_method = 'post'
        self.helper.form_class = 'flex flex-col'

        field_classes = 'block w-full rounded-md border-0 py-1.5 text-stone-900 shadow-sm ring-1 ring-inset ring-stone-300 placeholder:text-stone-400 focus:ring-2 focus:ring-inset focus:ring-amber-600 dark:bg-stone-800 dark:text-stone-50 dark:ring-stone-600 dark:placeholder:text-stone-500'
  
        self.fields['username'].widget.attrs.update({
            'class': field_classes
        })

        self.fields['password1'].widget.attrs.update({
            'class': field_classes
        })

        self.fields['password2'].widget.attrs.update({
            'class': field_classes
        })

        help_text_classes = "text-stone-600 dark:text-stone-400"
        
        self.fields['username'].help_text = self.format_help_text(self.fields['username'].help_text, help_text_classes)
        self.fields['password1'].help_text = self.format_help_text(self.fields['password1'].help_text, help_text_classes)
        self.fields['password2'].help_text = self.format_help_text(self.fields['password2'].help_text, help_text_classes)

        button_classes = "rounded-sm border border-amber-600 bg-amber-600 px-12 py-3 text-sm font-medium text-white hover:bg-transparent hover:text-amber-600 focus:ring-1 focus:outline-hidden w-full my-2"
        self.helper.add_input(Submit('submit', 'Registrarse', css_class=button_classes))

    def format_help_text(self, help_text, classes=''):
        if help_text:
            return mark_safe(f'<small class="{classes}"> {help_text} </small>')
        return help_text
    