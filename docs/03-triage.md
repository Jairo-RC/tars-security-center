# Investigación de tres alertas DNS de prioridad 1

**Pregunta:** ¿la firma SID 2018918 demuestra que tres dispositivos filtraron datos?

Suricata registró consultas UDP al puerto 53 del resolvedor local. Revisé la regla y contrasté sus condiciones con los registros EVE. El patrón coincide con consultas cuyo nombre termina en `api.account.xiaomi.com`. La clasificación de privacidad motivó la investigación.

| Hora local aproximada | Origen anonimizado | Destino |
|---|---|---|
| 01:30 | Equipo A | DNS local |
| 01:52 | Equipo B | DNS local |
| 03:29 | Equipo C | DNS local |

**Conclusión provisional.** La evidencia confirma consultas DNS. Se desconoce si la resolución tuvo éxito, si hubo una conexión posterior o qué información se transmitió. Una aplicación legítima podría explicar el patrón. La propiedad de los equipos sigue pendiente de validación.

## Cómo continuar el análisis

1. Comparar la asignación DHCP en el momento de cada evento con el inventario de NetAlertX. Una entrada actual de vecinos no acredita la identidad histórica.
2. Revisar en AdGuard Home la respuesta y el resultado de filtrado para cada consulta.
3. Buscar flujos posteriores hacia las direcciones resueltas y contrastar horario, volumen y servicio con el uso esperado.
4. Escalar si aparecen conexiones inesperadas o indicadores independientes. Documentar la justificación antes de ajustar una regla.

Conservé las tres alertas y la firma activa. El monitor de P1 utiliza una ventana móvil de 24 horas. Que un evento salga de la ventana no cierra la investigación.

[Inicio](../README.md)
