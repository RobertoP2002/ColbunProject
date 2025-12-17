from django.contrib import admin
from .models import Usuario, Reserva, Visitante, Calificacion, ContenidoWeb, Multimedia, Estadistica, NotificacionEmail

admin.site.register(Usuario)
admin.site.register(Reserva)
admin.site.register(Visitante)
admin.site.register(Calificacion)
admin.site.register(ContenidoWeb)
admin.site.register(Multimedia)
admin.site.register(Estadistica)
admin.site.register(NotificacionEmail)