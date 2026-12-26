# JADE · Un endpoint devolvía HTTP 500 con el contenedor saludable

**Proyecto personal de desarrollo y operación** · Python, FastAPI, PostgreSQL, Redis, Nginx y Docker Compose.

La aplicación registra parámetros de calidad del agua de piscinas. El panel consultaba las alertas de los últimos siete días. Algunas peticiones respondían con HTTP 200 y otras con HTTP 500.

## Del síntoma a la causa

Revisé los accesos de Nginx y seguí la traza de FastAPI hasta el servicio que evaluaba los registros. Una medición cualitativa entraba en el recorrido de rangos numéricos.

```text
ValueError: could not convert string to float: 'Transparente'
```

El estado de salud del contenedor no ejercitaba ese caso. También comprobé que el SHA-256 del código corregido en el host difería del que seguía en ejecución.

## Corrección y validación

- Traté la transparencia como categoría. «Turbia» genera una alerta cualitativa y «Transparente» es el valor esperado.
- Excluí el campo de la conversión numérica junto con color, olor y presencia de sustancias extrañas.
- Conservé la imagen anterior y la configuración de Compose para poder revertir el cambio. Actualicé el backend y contrasté nuevamente los hashes.
- Verifiqué la coincidencia del código desplegado y la respuesta HTTP 200 del endpoint de alertas.

**Pruebas de regresión propuestas:** cubrir valores normales y anómalos de transparencia, mediciones numéricas fuera de rango y registros incompletos. Comprobar tanto el estado HTTP como el contenido de cada alerta.

[Inicio](../README.md)
