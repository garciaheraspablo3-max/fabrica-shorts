# PROGRESO

Última actualización: Etapa 1 (código hecho, falta la prueba real con Drive).

## Estado por etapas
| Etapa | Estado |
|---|---|
| 1 Base (Drive + inspección + workflow de prueba) | Código listo. **Pendiente de probar con Drive real** (los workflows solo se pueden lanzar desde `main`). |
| 2 PvZ de punta a punta | Sin empezar |
| 3 GTA paso A | Sin empezar |
| 4 GTA paso B | Sin empezar |
| 5 Pulido | Sin empezar |

## Decisiones técnicas
- Drive se lee con `google-auth` + peticiones REST, permiso `drive.readonly`. No se escribe nunca en Drive.
- `GOOGLE_DRIVE_FOLDER_ID` se interpreta como la carpeta `FabricaShorts`; si apuntase a su padre, se desciende sola.
- Descargas en `.cache/drive` (se reutilizan si el archivo no cambió); el trabajo se hace en `trabajo/`.
- Si un guion es un Documento de Google en vez de `.txt`, se exporta como texto.

## Nombres de Drive que no cumplen la convención
(Se rellena con el informe `arbol-drive.md` del workflow "Prueba de Drive". No se renombra nada.)

## Qué hago yo a mano
- Fusionar la Pull Request en `main` (una vez) para poder lanzar los workflows.

## Informes automáticos
<!-- INFORMES -->
