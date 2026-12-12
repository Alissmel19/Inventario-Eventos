from django.urls import path
from . import views


urlpatterns = [

    # Dashboard
    path(
        "",
        views.dashboard,
        name="dashboard"
    ),

    # Nueva cotización
    path(
        "cotizaciones/nueva/",
        views.nueva_cotizacion,
        name="nueva_cotizacion"
    ),

    # Registro de eventos
    path(
        "eventos/",
        views.registro_eventos,
        name="registro_eventos"
    ),

    # Cerrar sesión
    path(
        "logout/",
        views.logout_view,
        name="logout"
    ),
    
    path(
        "cotizaciones/<int:cotizacion_id>/pdf/",
        views.pdf_cotizacion,
        name="pdf_cotizacion",
    ),

    path(
    "reservas-web/",
    views.reservas_web,
    name="reservas_web"
    ),

    path(
        "reservas-web/<int:reserva_id>/",
        views.detalle_reserva_web,
        name="detalle_reserva_web"
    ),

    path(
        "reservas-web/<int:reserva_id>/rechazar/",
        views.rechazar_reserva_web,
        name="rechazar_reserva_web"
    ),
        path(
        "cotizaciones/",
        views.lista_cotizaciones,
        name="lista_cotizaciones"
    ),
    path(
    "cotizaciones/<int:cotizacion_id>/editar/",
    views.editar_cotizacion,
    name="editar_cotizacion"
),

    path(
        "cotizaciones/<int:cotizacion_id>/",
        views.detalle_cotizacion,
        name="detalle_cotizacion"
    ),

    path(
        "cotizaciones/<int:cotizacion_id>/estado/",
        views.actualizar_estado_cotizacion,
        name="actualizar_estado_cotizacion"
    ),

    path(
        "cotizaciones/<int:cotizacion_id>/editar/",
        views.editar_cotizacion,
        name="editar_cotizacion"
    ),

    path(
        "cotizaciones/<int:cotizacion_id>/eliminar/",
        views.eliminar_cotizacion,
        name="eliminar_cotizacion"
    ),
    path(
        "hospedaje/calendario/",
        views.pagina_calendario_hospedaje,
        name="pagina_calendario_hospedaje"
    ),

    path(
        "hospedaje/calendario/datos/",
        views.calendario_hospedaje,
        name="calendario_hospedaje_datos"
    ),

]