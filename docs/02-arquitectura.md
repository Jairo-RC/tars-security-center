# Arquitectura y decisiones de diseño

```mermaid
flowchart LR
 S[Suricata EVE] --> M[Correlador Python]
 C[CrowdSec] --> M
 F[Fail2ban] --> M
 M --> D[(SQLite)]
 D --> Q[Cola de correlación]
 Q --> U[Socket Unix]
 N[Cola de seguridad] --> U
 U --> T[Emisor Telegram]
 D --> K[Controles de correlación]
 K --> A[Uptime Kuma]
 I[AIDE] --> A
 N --> A
 A --> P[Panel HTML]
 D --> P
 R[Red, hardware, Docker y respaldos] --> P
 P --> V[HTTPS privado con Tailscale]
```

El esquema agrupa los recolectores por función. El panel se genera periódicamente en Ubuntu. El navegador consulta el último HTML disponible y conserva el intervalo elegido. Actualizar la vista no fuerza una medición nueva de cada sensor.

## Decisiones

- **Recursos.** Usé tareas breves de systemd y SQLite en un equipo con 6 GB de RAM. Separé los intervalos de recolección de la actualización visual. La memoria disponible y la presión del sistema ayudan a interpretar el uso de swap.
- **Correlación.** Comparé una dirección IP entre fuentes distintas con una diferencia máxima de cinco minutos. Agrupé repeticiones por IP y motivo durante 30 minutos. NAT, DHCP y direcciones compartidas requieren comprobar la identidad del equipo.
- **Red.** NetAlertX aporta inventario y equipos pendientes de clasificación. AdGuard Home proporciona DNS y DHCP. ntopng permite examinar tráfico. SmokePing y RRDtool comparan el router con seis destinos externos para distinguir degradación local de problemas aguas arriba.
- **Acceso.** Utilicé Tailscale Serve, permisos por origen y puerto, UFW y nftables. Para NetAlertX restringí el panel al bucle local y protegí la API frente a conexiones externas. Revisé los puertos desde otro equipo.
- **Contenedores.** Docker Compose, Dozzle con proxy del socket, Portainer y Beszel cubren despliegue, registros y recursos. Comprobé el país de salida de tres gateways Gluetun con Surfshark. Un contenedor saludable puede seguir devolviendo errores en una ruta de la aplicación.
- **Hardware.** Registré temperaturas, alimentación, batería, uso del disco, SMART y desgaste estimado del SSD. Los resultados de SMART complementan las copias de seguridad.

## Evolución del panel

| Versión | Incorporación |
|---|---|
| 1.0–1.1 | Vista SOC, ventanas de tiempo, distribución por prioridad y firmas |
| 1.2–1.3 | Inventario, DNS, infraestructura y sensores |
| 1.4.1–1.5 | Docker, VPN, latencia y pérdida de paquetes |
| 1.6 | Inventario de copias y señales de recuperación |
| 1.7–1.7.3 | Tendencias, puntuación, actualización dinámica y entrega independiente |

El Security Score pondera controles por categoría. La cobertura identifica cuánto pudo medirse. En una lectura hubo 84,8 puntos sobre 100 y 93,8 % de cobertura. El porcentaje de cobertura no expresa probabilidad de intrusión. Los controles sin datos se muestran por separado.

[Inicio](../README.md)
