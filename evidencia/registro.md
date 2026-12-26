# Registro de evidencias · diciembre de 2026

Selección de salidas del laboratorio. Se han omitido nombres de equipos, direcciones, rutas privadas, credenciales y datos ajenos a los casos. Los extractos corresponden a ejecuciones distintas. La imagen del README es una visualización editorial de estos resultados.

## E01 · Antes de separar la entrega

```text
Correlation Engine DOWN Motor con error · exit-code
Event Ingestion DOWN Sin datos vigentes
Critical Alerts DOWN 3 P1 en 24 h
Event Database UP SQLite íntegra
Notification Queue DOWN 4 pendientes
Security Notifications DOWN 1 avisos de seguridad pendientes
```

## E02 · V1.7.2

```text
IDS P1 · 3
IDS P2 · 340
IDS P3 · 42461
Correlation Engine UP Último fin hace 7 s · reintentos 0
Event Ingestion UP 3/3 lecturas correctas
Notification Queue DOWN 4 pendientes
Security Notifications DOWN 1 avisos de seguridad pendientes
```

El total es la suma de los tres niveles en esta lectura. En el ensayo aislado de creación del proceso se obtuvo `PermissionError: [Errno 1] Operation not permitted`.

## E03 · V1.7.3, después del reintento

```text
Correlation Engine UP Último fin hace 7 s · reintentos 0
Event Ingestion UP 3/3 lecturas correctas
Critical Alerts DOWN 3 P1 en 24 h
Correlated Incidents UP 0 coincidencias en 24 h
Event Database UP SQLite íntegra
Processing Backlog UP 27 KiB sin leer
Notification Queue UP 0 pendientes
Security Notifications UP 0 avisos de seguridad pendientes
```

En la consulta inmediata del panel figuraba `TARS 1.7.3 · UP 18 DOWN 3 N/D 0 Cola 0`. Se confirmó la recuperación local de las colas. Falta evidencia de la siguiente sincronización del panel.

## E04 · Copia externa

```text
Debian DOWN Antigüedad fuera del límite 38.2 h
Debian UP 3 copias SHA256 OK, mayor antigüedad 15.3 h
Aceptado por Kuma: Debian
```

## E05 · AIDE y contenedores

```text
Total number of entries: 786
Added entries: 4
Removed entries: 0
Changed entries: 4
```

```text
Docker 18 / 18 activos · unhealthy 0
```

Los tres gateways devolvieron los países esperados en la prueba. El inventario refleja ese momento, sin garantía de disponibilidad continua.

[Inicio](../README.md)
