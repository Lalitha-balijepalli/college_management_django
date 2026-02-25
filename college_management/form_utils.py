"""
Utility to add Bootstrap classes to all form fields automatically.
Usage: Call add_bootstrap_classes(form) in views, or use a custom base form.
"""

WIDGET_CLASS_MAP = {
    'TextInput': 'form-control',
    'NumberInput': 'form-control',
    'EmailInput': 'form-control',
    'DateInput': 'form-control',
    'Textarea': 'form-control',
    'Select': 'form-select',
    'CheckboxInput': 'form-check-input',
    'FileInput': 'form-control',
    'PasswordInput': 'form-control',
    'URLInput': 'form-control',
    'DecimalField': 'form-control',
}


class BootstrapFormMixin:
    """Mixin to auto-add Bootstrap classes to form widgets."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            widget_name = field.widget.__class__.__name__
            css_class = WIDGET_CLASS_MAP.get(widget_name, 'form-control')
            existing = field.widget.attrs.get('class', '')
            field.widget.attrs['class'] = f"{existing} {css_class}".strip()
