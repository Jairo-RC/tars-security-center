# TARS Security Center · Laboratorio de operaciones de seguridad

**Jairo Abelardo Rodríguez Castro** · Proyecto personal · Costa Rica · Diciembre de 2026

![Resumen del incidente de entrega y recuperación de TARS](evidencia/TARS.png)

Construí TARS en un servidor Ubuntu con 6 GB de RAM para responder tres preguntas durante una alerta. ¿Siguen llegando eventos? ¿Hay señales de la misma actividad en más de una fuente? ¿Llegó el aviso al responsable?

La diferencia se hizo evidente cuando Telegram dejó de entregar avisos. El motor seguía registrando eventos, pero su código de salida hacía que varios controles de Uptime Kuma marcaran datos vencidos. Separé la entrega del procesamiento y conservé los mensajes en cola. [Leer la investigación y la solución](docs/01-incidente.md).

## Alcance observado

| Dato | Qué significa |
|---|---|
| 42.804 alertas IDS en una ventana de 24 h | 3 P1, 340 P2 y 42.461 P3. Varias firmas pueden describir la misma actividad. |
| 21 controles en Kuma | 6 de integridad, 8 de detección y 7 de correlación. |
| 786 entradas de AIDE | Archivos, directorios y enlaces incluidos en la revisión. |
| 18 contenedores y 3 salidas VPN | Inventario observado en la validación de Docker. |
| 3 copias externas verificadas | JADE, Kuma y Homelab en Debian. |

Las mediciones proceden de distintos momentos del laboratorio. [Consultar los extractos y sus límites](evidencia/registro.md).

## Recorrido técnico

- [Arquitectura y evolución](docs/02-arquitectura.md) · Python, SQLite, systemd, Docker y supervisión de red.
- [Análisis de tres alertas P1](docs/03-triage.md) · Cómo interpretar una consulta DNS y decidir qué investigar.
- [Integridad, respaldos y recuperación](docs/04-recuperacion.md) · AIDE, GPG, SHA-256 y Debian.
- [JADE](docs/05-jade.md) · Diagnóstico de un HTTP 500 en FastAPI, despliegue y reversión.
- [Demostración reproducible](demo/README.md) · Correlación temporal con datos sintéticos.

## Probar la lógica

Desde la raíz del proyecto, con Python 3.10 o posterior, sin permisos administrativos ni dependencias externas:

```bash
python3 demo/correlacion.py
```

La demostración usa una base SQLite en memoria. Esta documentación pública omite credenciales, identificadores de dispositivos, configuraciones operativas y registros completos. La muestra permite evaluar la lógica sin acceso a mi infraestructura.

[Perfil de GitHub](https://github.com/Jairo-RC) · [LinkedIn](https://www.linkedin.com/in/jairo-rodriguez-castro/)
