from django import forms
from .models import Usuario, Reserva, Visitante, Calificacion, ContenidoWeb, Multimedia, Estadistica

class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['tipo_usuario', 'rol', 'nombre', 'email', 'password_hash', 'telefono', 'institucion', 'requiere_login', 'activo']
        widgets = {
            'tipo_usuario': forms.Select(attrs={'class': 'form-select'}),
            'rol': forms.Select(attrs={'class': 'form-select'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre completo'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'}),
            'password_hash': forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Contraseña'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+56 9 1234 5678'}),
            'institucion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de institución (opcional)'}),
            'requiere_login': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'password_hash': 'Contraseña',
        }


class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'correo@ejemplo.com'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Contraseña'
        })
    )


class RegistroPublicoForm(forms.ModelForm):
    """Formulario de registro público para usuarios visitantes"""
    password = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Mínimo 8 caracteres'
        }),
        min_length=8,
        help_text='Mínimo 8 caracteres'
    )
    password_confirmacion = forms.CharField(
        label='Confirmar Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Repite tu contraseña'
        })
    )

    class Meta:
        model = Usuario
        fields = ['nombre', 'email', 'telefono', 'institucion']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre completo'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+56 9 1234 5678 (opcional)'}),
            'institucion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Colegio, Universidad, Empresa (opcional)'}),
        }
        labels = {
            'nombre': 'Nombre Completo',
            'email': 'Correo Electrónico',
            'telefono': 'Teléfono',
            'institucion': 'Institución',
        }

    def clean_email(self):
        """Valida que el email no esté registrado"""
        email = self.cleaned_data.get('email')
        if Usuario.objects.filter(email=email).exists():
            raise forms.ValidationError('Este correo electrónico ya está registrado.')
        return email

    def clean(self):
        """Valida que las contraseñas coincidan"""
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_confirmacion = cleaned_data.get('password_confirmacion')

        if password and password_confirmacion:
            if password != password_confirmacion:
                raise forms.ValidationError('Las contraseñas no coinciden.')
        
        return cleaned_data


class ReservaForm(forms.ModelForm):
    """Formulario de reserva con validación dinámica de fechas y capacidad"""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Configurar fecha mínima dinámica (hoy)
        from datetime import date
        hoy = date.today()
        self.fields['fecha_visita'].widget.attrs.update({
            'min': hoy.strftime('%Y-%m-%d'),
            'max': '2026-05-31'
        })

    class Meta:
        model = Reserva
        fields = ['nombre_coordinador', 'email_coordinador', 'fecha_visita', 'hora_inicio', 'numero_visitantes', 'tipo_grupo', 'nombre_institucion', 'observaciones']
        widgets = {
            'nombre_coordinador': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre completo del coordinador'}),
            'email_coordinador': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'}),
            'fecha_visita': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'hora_inicio': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time', 'min': '09:00', 'max': '17:00', 'step': '900'}),
            'numero_visitantes': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Máximo 45 visitantes', 'min': '1', 'max': '45'}),
            'tipo_grupo': forms.Select(attrs={'class': 'form-select'}),
            'nombre_institucion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de la institución'}),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Observaciones adicionales (opcional)'}),
        }
        labels = {
            'nombre_coordinador': 'Nombre del Coordinador',
            'email_coordinador': 'Correo Electrónico Válido',
            'fecha_visita': 'Fecha de Visita',
            'hora_inicio': 'Hora de Inicio',
            'numero_visitantes': 'Número de Visitantes',
            'tipo_grupo': 'Tipo de Grupo',
            'nombre_institucion': 'Nombre de la Institución',
            'observaciones': 'Observaciones',
        }

    def clean_numero_visitantes(self):
        """Valida capacidad máxima de 45 visitantes"""
        numero = self.cleaned_data.get('numero_visitantes')
        if numero is not None:
            if numero > 45:
                raise forms.ValidationError('El número de visitantes no puede superar 45 personas.')
            if numero < 1:
                raise forms.ValidationError('El número de visitantes debe ser al menos 1.')
        return numero

    def clean_fecha_visita(self):
        """Valida que la fecha sea desde hoy hasta 2026"""
        from datetime import date
        fecha = self.cleaned_data.get('fecha_visita')
        if fecha:
            hoy = date.today()
            if fecha < hoy:
                raise forms.ValidationError('La fecha de visita no puede ser anterior al día de hoy.')
            if fecha.year > 2026:
                raise forms.ValidationError('La fecha de visita no puede ser posterior al año 2026.')
        return fecha

    def clean_hora_inicio(self):
        """Valida horario de atención: 09:00 a 17:00"""
        from datetime import time
        hora = self.cleaned_data.get('hora_inicio')
        if hora:
            # Validar que la hora esté entre 9:00 AM y 5:00 PM
            if hora < time(9, 0) or hora > time(17, 0):
                raise forms.ValidationError('La hora de visita debe estar entre las 09:00 y las 17:00 horas.')
        return hora

class ReservaAprobacionForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['estado', 'motivo_rechazo']
        widgets = {
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'motivo_rechazo': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Solo si se rechaza la reserva'}),
        }


class VisitanteForm(forms.ModelForm):
    class Meta:
        model = Visitante
        fields = ['nombre', 'rut', 'edad', 'tipo_visitante']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre completo'}),
            'rut': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '12345678-9'}),
            'edad': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Edad'}),
            'tipo_visitante': forms.Select(attrs={'class': 'form-select'}),
        }


class CalificacionForm(forms.ModelForm):
    class Meta:
        model = Calificacion
        fields = ['puntuacion', 'comentario']
        widgets = {
            'puntuacion': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'max': '5', 'placeholder': 'Del 1 al 5'}),
            'comentario': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Cuéntanos tu experiencia'}),
        }


class CalificacionModeracionForm(forms.ModelForm):
    """Formulario para moderar testimonios (aprobar/rechazar)"""
    class Meta:
        model = Calificacion
        fields = ['publicado']
        widgets = {
            'publicado': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'publicado': 'Aprobar y Publicar Testimonio',
        }


class ContenidoWebForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Limitar las opciones de tipo_pagina a solo NOTICIAS y GALERIA
        self.fields['tipo_pagina'].choices = [
            ('NOTICIAS', 'Noticias'),
            ('GALERIA', 'Galería de Fotos'),
        ]
    
    class Meta:
        model = ContenidoWeb
        fields = ['tipo_pagina', 'titulo', 'cuerpo_texto', 'imagen', 'estado']
        widgets = {
            'tipo_pagina': forms.Select(attrs={'class': 'form-select'}),
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título del contenido'}),
            'cuerpo_texto': forms.Textarea(attrs={'class': 'form-control', 'rows': 10, 'placeholder': 'Contenido de la página'}),
            'imagen': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'tipo_pagina': 'Tipo de Contenido',
            'titulo': 'Título',
            'cuerpo_texto': 'Descripción/Contenido',
            'imagen': 'Imagen Principal',
            'estado': 'Estado de Publicación',
        }


class MultimediaForm(forms.ModelForm):
    class Meta:
        model = Multimedia
        fields = ['id_contenido', 'nombre_archivo', 'tipo', 'categoria', 'descripcion', 'url_almacenamiento']
        widgets = {
            'id_contenido': forms.Select(attrs={'class': 'form-select'}),
            'nombre_archivo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre descriptivo del archivo'}),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Descripción opcional'}),
            'url_almacenamiento': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*,video/*,.pdf'}),
        }
        labels = {
            'id_contenido': 'Asociar a Contenido Web (Opcional)',
            'nombre_archivo': 'Nombre del Archivo',
            'tipo': 'Tipo de Archivo',
            'categoria': 'Categoría',
            'descripcion': 'Descripción',
            'url_almacenamiento': 'Archivo',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Hacer id_contenido opcional
        self.fields['id_contenido'].required = False


class EstadisticaForm(forms.ModelForm):
    class Meta:
        model = Estadistica
        fields = ['fecha', 'total_visitantes', 'visitantes_colegios', 'visitantes_turistas', 'reservas_aprobadas', 'visitas_web']
        widgets = {
            'fecha': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'total_visitantes': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Total visitantes'}),
            'visitantes_colegios': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Visitantes colegios'}),
            'visitantes_turistas': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Visitantes turistas'}),
            'reservas_aprobadas': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Reservas aprobadas'}),
            'visitas_web': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Visitas al sitio web'}),
        }


class ReservaFiltroForm(forms.Form):
    estado = forms.ChoiceField(
        choices=[('', 'Todos los estados')] + list(Reserva.ESTADO_CHOICES),
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    tipo_grupo = forms.ChoiceField(
        choices=[('', 'Todos los tipos')] + list(Reserva.TIPO_GRUPO_CHOICES),
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    fecha_desde = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )
    
    fecha_hasta = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )


class ContenidoFiltroForm(forms.Form):
    tipo_pagina = forms.ChoiceField(
        choices=[('', 'Todos los tipos')] + list(ContenidoWeb.TIPO_PAGINA_CHOICES),
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    estado = forms.ChoiceField(
        choices=[('', 'Todos los estados')] + list(ContenidoWeb.ESTADO_CHOICES),
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )


class TestimonioFiltroForm(forms.Form):
    """Formulario para filtrar testimonios en moderación"""
    estado = forms.ChoiceField(
        choices=[
            ('', 'Todos'),
            ('pendiente', 'Pendientes'),
            ('aprobado', 'Aprobados'),
            ('rechazado', 'Rechazados'),
        ],
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    puntuacion = forms.ChoiceField(
        choices=[('', 'Todas las puntuaciones')] + [(str(i), f'{i} estrellas') for i in range(1, 6)],
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )