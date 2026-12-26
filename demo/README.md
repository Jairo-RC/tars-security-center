# Demostración reproducible

Ejecuta `python3 demo/correlacion.py` desde la raíz. El ejemplo extrae la función de correlación de TARS 1.7.3 y añade una prueba local con reloj fijo, identificadores ficticios y direcciones reservadas para documentación. Solo utiliza la biblioteca estándar. No abre conexiones ni entrega mensajes.

Se introducen siete registros. Uno tiene un identificador repetido. Dos fuentes comparten IP exactamente a 300 segundos de distancia. Otra lectura llega a 301 segundos. Dos eventos P1 para una segunda IP comparten motivo. Una tercera IP no coincide.

Resultado esperado:

```text
6 eventos únicos | 1 coincidencia | 1 aviso P1 agrupado | 2 en cola
```

Para comprobar el límite temporal, cambia el segundo registro de `now-200` a `now-199`. La aserción de coincidencia debe fallar. Restaura el valor original antes de confirmar cambios. La prueba cubre el procesamiento local, sin simular el transporte de Telegram.

[Inicio](../README.md)
