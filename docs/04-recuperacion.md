# Integridad y recuperación

## Control de cambios

Configuré AIDE para comparar rutas seleccionadas con una referencia aprobada. Probé la detección con un archivo temporal y observé que habilitar un temporizador también crea un enlace que debe revisarse.

Tras instalar la V1.7.3, AIDE informó 786 entradas, cuatro altas, cuatro modificaciones y cero eliminaciones. Las altas correspondían al socket, su enlace, la plantilla de servicio y el emisor. Cambiaron tres scripts y los permisos del archivo de credenciales pasaron de 0664 a 0600.

**Criterio de aprobación:** comparar los archivos con el paquete validado, verificar propietario, permisos y destino del enlace, revisar toda diferencia y aprobar únicamente el hash de esa revisión. Después debe ejecutarse un ciclo limpio. El registro disponible termina antes de la aprobación final de la V1.7.3.

## Recuperación de una copia externa atrasada

Ubuntu genera respaldos cifrados con GPG y AES-256. Debian descarga los archivos mediante SSH y comprueba su integridad. Hay temporizadores separados para copias y ensayos de recuperación.

| Paso | Evidencia observada |
|---|---|
| Detectar | El monitor de Debian notificó una antigüedad de 38,2 h tras el arranque. |
| Diagnosticar | Homelab terminó con salida 1. El monitor de DR terminó con salida 0 porque comunicó correctamente el estado DOWN. |
| Recuperar | Volví a ejecutar las transferencias de Homelab, Kuma y JADE y después el verificador. |
| Verificar | Tres comprobaciones SHA-256 correctas. La mayor antigüedad bajó a 15,3 h y Kuma aceptó UP. |

Una suma coincidente comprueba la consistencia con el manifiesto. Para demostrar recuperación completa hay que descifrar en un entorno aislado, verificar la base, iniciar la aplicación y probar una operación funcional. Queda pendiente medir el tiempo de restauración completo y automatizar reintentos tras el arranque de Debian.

[Inicio](../README.md)
