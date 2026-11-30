# AGENTS.md — Plataforma de Vinculación Universitaria ("LinkedIn Universitario")

> Contexto para agentes de IA. Léelo completo antes de escribir código.
> Proyecto de Hackathon 2026 — Tema: **ODS 8 (Trabajo decente y crecimiento económico)**.
> Idioma del producto, UI y comentarios de negocio: **español (México)**. Código (nombres de variables, modelos, funciones): **inglés**.

## 0. Contexto del Hackathon (LEER PRIMERO)

Evento: **Hackathon Halcón 2026 "Emprendimiento Tecnológico"**, Universidad Tecnológica de Tulancingo (UTEC). Duración: 24 h presenciales.
Este repo cubre **solo la parte de TI** (Desarrollo y Gestión de Software / TSU DSM). **Ignorar todo lo de negocios/mercadotecnia** (mix de marketing, filosofía empresarial, viabilidad financiera, etc.): lo hace otro equipo.

### Reto asignado
ODS 8 — Trabajo decente y crecimiento económico (ideas de referencia del evento: empleo inclusivo, formación profesional, emprendimiento sostenible, mentoría laboral). La plataforma debe presentarse explícitamente como respuesta a este ODS.

### Entregable de TI: "Prueba de concepto" (PDF)
Todo el material de documentación vive en `docs/` y debe poder generarse a partir del código y este archivo:
1. Contexto del problema
2. Problemática
3. Objetivo
4. Alcance
5. Justificación
6. Requerimientos funcionales
7. Asignación de actividades (quién hizo qué)
8. Diseño del sistema (boceto → viene de Figma, lo hace una compañera)
9. Estructura de la base de datos (diagrama ER; se puede generar con `django-extensions graph_models` o dbdiagram)
10. Código fuente de la aplicación
11. URL del proyecto desplegado **o** repositorio privado


### Criterios con los que evalúa el jurado
Originalidad, **viabilidad técnica**, calidad de la presentación, impacto en el sector comercial de la región, sustentabilidad del modelo y **funcionalidad del prototipo**. En TI pesa sobre todo que el prototipo **funcione en vivo** de punta a punta.

### Enfoque de interfaz: funcional primero, bonito después
- Las interfaces se diseñan en **Figma** por una compañera. Tu trabajo es la **funcionalidad**; la UI puede verse fea y básica.
- Usa Bootstrap 5 por defecto, HTML semántico y **casi nada de CSS propio**. El poco CSS va en `static/css/custom.css`.
- Estructura los templates con `base.html` + `includes/` y clases/ids descriptivos, para que luego sea fácil aplicar el diseño de Figma sin reescribir lógica.
- No gastes tiempo en pulir estilos, animaciones ni responsividad fina. No agregues frameworks de frontend.

### Política de IA generativa (OBLIGATORIA — su omisión descalifica al equipo)
El evento permite usar IA, pero exige **documentar claramente su uso** (qué elementos de texto, código o imágenes fueron generados con IA). **Omitirlo = descalificación inmediata.** Los participantes son responsables de cualquier contenido inexacto, sesgado u ofensivo, venga de donde venga.

Reglas para el agente:
- Mantén un archivo **`docs/AI_LOG.md`**. Después de cada cambio significativo (nuevo módulo, modelo, vista, documento, imagen), **agrega una entrada** con: fecha/hora, herramienta y modelo, prompt resumido o literal, qué se generó (código / texto / imagen), archivos afectados y si un humano lo revisó.
- Esto no aplica si se te pide la generación de algun documento.
- No inventes citas, datos, estadísticas ni referencias. Si no hay fuente, dilo.
- No copies código o texto de otros proyectos sin atribución (plagio = sanción). **No se puede reutilizar un proyecto anterior**: todo debe hacerse durante el evento.

### Prioridades de tiempo
1. Flujo de punta a punta funcionando (sección 2) con datos de demo.
2. Despliegue (URL) o, si no hay tiempo, repo privado + video.
3. Documentación de `docs/` y `AI_LOG.md` completos.
4. Extras (favoritos, notificaciones, comentarios, colaborativos).

## 1. Qué es el proyecto

Plataforma web donde estudiantes universitarios publican sus proyectos académicos (prototipos, integradoras, emprendimientos) como evidencia de sus habilidades, y empresas/reclutadores/inversionistas los encuentran, los contactan o les publican retos reales.

- **Estudiante:** portafolio verificado y 100% gratuito.
- **Empresa:** explora gratis (solo resumen); con suscripción ve ficha completa, contacta y publica retos ilimitados.
- **Universidad (ej. UTEC):** las empresas publican retos que los alumnos resuelven como Integradora o estadía.

## 2. Prioridad de alcance (IMPORTANTE)

Hay dos niveles. **Construye siempre el nivel Prototipo** salvo que se pida explícitamente lo contrario.

| Capa | Prototipo (Hackathon) — HACER | Versión escalable — NO implementar aún |
|---|---|---|
| Backend | Python 3 + Django (MVT) | + Django REST Framework (solo si hay app móvil/frontend separado) |
| Frontend | HTML5, CSS3, Bootstrap 5, JS vanilla | Igual |
| BD | SQLite (o PostgreSQL) | PostgreSQL |
| Auth | Sesiones de Django + verificación de correo institucional (dominio en lista blanca + código por correo) | OAuth Google/Microsoft, JWT |
| Pagos | Suscripción **simulada** (campo booleano `suscrito`) | Stripe / Mercado Pago + webhooks |
| Archivos | Almacenamiento local (`MEDIA_ROOT`) | AWS S3 / Cloudinary |
| Notificaciones | Dentro de la plataforma (se ven al recargar) | Tiempo real con Django Channels |

**No usar** en el prototipo: WebSockets, cobros reales, almacenamiento en la nube, DRF/JWT (a menos que se pida).

### Debe funcionar de punta a punta (demo en vivo)
1. Registro por rol y verificación del correo institucional
2. Perfil de estudiante y de empresa
3. Publicar proyecto con fotos, estado y etapas
4. Feed con filtros por carrera y categoría
5. Vista limitada vs. ficha completa (según suscripción simulada)
6. Botón "Contactar"
7. Publicar un reto y postularse

### Si da tiempo (prioridad baja)
Guardar para después (favoritos), notificaciones, comentarios técnicos, proyectos colaborativos.

### Fuera del prototipo
Cobros reales, almacenamiento en la nube, notificaciones en tiempo real, panel de reportes avanzado.

## 3. Roles y reglas de negocio

Hay **2 roles comerciales**. El administrador (superuser/staff de Django) es solo gestión interna, no un tercer rol.

### Estudiante (gratis)
- Se registra solo con correo institucional. Se valida el dominio contra una **lista blanca configurable** (ej. `.edu.mx`, dominio UTEC — *pendiente de confirmar*).
- Correos personales (`@gmail.com`, etc.) **se rechazan** en el registro de estudiante.
- Se envía un código de verificación; al confirmarlo obtiene la insignia **"Estudiante Verificado"**.
- Guardar `verified_at`; debe poder pedirse revalidación cada 6–12 meses. Al egresar conserva portafolio con insignia **"Egresado"**.
- Puede: crear perfil, publicar proyectos ilimitados, postularse a retos (solo o en equipo).
- Correo y teléfono **nunca son públicos**; solo se comparten mediante el botón "Contactar".

### Empresa / Reclutador / Inversionista (freemium + suscripción)
- Registro con correo + contraseña (recuperación de contraseña aplica solo a estas cuentas).
- Verificación opcional con RFC / Constancia de Situación Fiscal / sitio web → insignia **"Empresa Verificada"**; si no, **"Sin verificar"** (los negocios informales NO se bloquean).
- **Sin suscripción:** explora el feed, filtros, ve solo el resumen, guarda favoritos, publica **su primer reto gratis**.
- **Con suscripción:** ficha técnica completa, línea de tiempo/bitácora, enlaces a repo (GitHub/GitLab) y demo, contacto directo / solicitar entrevista, comentarios técnicos, retos ilimitados.

## 4. Modelo de dominio (sugerido)

Apps Django sugeridas: `accounts`, `profiles`, `projects`, `challenges`, `notifications`, `core`.

- `User` (custom, `AbstractUser`) con `role` ∈ {`student`, `company`}
- `StudentProfile`: foto, carrera, institución, cuatrimestre/semestre, habilidades, `verified_at`, `is_alumni`
- `CompanyProfile`: nombre, giro/sector, logo, descripción, sitio web, RFC (opcional), `verification_status`, `suscrito` (bool simulado)
- `Project`: título, categoría, estado (`en_desarrollo` | `prototipo` | `finalizado`), qué/para qué/por qué funciona, problemática, objetivo, justificación, tecnologías, enlaces repo/demo
- `ProjectMedia` (fotos/video), `ProjectStage` (etapas de la línea de tiempo)
- `ProjectMember` (proyecto, estudiante, rol: Frontend/Backend/Diseño/BD…) — para colaborativos
- `SavedProject` (empresa ↔ proyecto)
- `Challenge`: empresa, descripción, habilidades requeridas, modalidad (`integradora` | `estadia` | `practicas` | `freelance` | `empleo`), fecha límite
- `Application` (postulación): reto, estudiante/equipo, estado (`pendiente` | `aceptada` | `rechazada`)
- `Notification`: destinatario, tipo (vista, guardado, contacto, postulación), leída
- `Comment` (feedback técnico en proyecto)

## 5. Control de acceso (crítico)

- Toda restricción Premium se valida **en el servidor** (vista/decorador/mixin), nunca solo ocultando elementos en el template.
- Sugerido: mixins/decoradores `student_required`, `company_required`, `subscription_required`.
- Contenido por nivel: **público** (resumen) / **privado** (autor) / **Premium** (ficha completa, bitácora, repos, documentación).
- El estudiante decide qué información de su proyecto es pública y cuál restringida.

## 6. Seguridad y privacidad

- Contraseñas con hashers de Django. Nunca guardar datos bancarios.
- Proteger contra CSRF, XSS, inyección SQL (usar ORM, `{% csrf_token %}`, no usar `|safe` con input de usuario).
- Validar tipo y tamaño de archivos subidos y validar URLs de repositorios.
- HTTPS en producción; secretos solo en variables de entorno (`.env`, nunca commiteado).
- Registrar acciones importantes (publicaciones, accesos a contenido Premium, cambios de suscripción).
- Cumplir con la legislación mexicana de protección de datos personales (LFPDPPP); pedir consentimiento de cada integrante antes de publicar sus datos/foto en proyectos colaborativos.
- Fomentar aceptación de términos y confidencialidad entre estudiantes y empresas.

## 7. Convenciones de código

- Django MVT con vistas basadas en clases cuando simplifique; vistas basadas en funciones para lógica simple.
- Templates con herencia (`base.html`), componentes reutilizables (`includes/`), Bootstrap 5 responsivo (móvil, tablet, escritorio).
- JS vanilla, sin frameworks pesados. Sin build step salvo que se pida.
- Migraciones siempre versionadas. Datos de demo en un fixture o comando (`manage.py seed_demo`) con estudiantes, empresas, proyectos y retos de ejemplo.
- Textos de UI en español; usar `gettext` solo si se pide i18n.
- Mensajes de commit claros y en español o inglés de forma consistente.
- Tests mínimos para: validación de dominio institucional, restricciones Premium, flujo de postulación.

## 8. Comandos habituales

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
python manage.py test
```

## 9. Pendientes por confirmar (no asumir; dejar configurable)

- [x] Dominio institucional de la UTEC: **`utectulancingo.edu.mx`** (los correos de alumnos tienen forma `matrícula@utectulancingo.edu.mx`). Configurar `ALLOWED_STUDENT_DOMAINS = ["utectulancingo.edu.mx"]` en settings y mantenerlo como lista para sumar otras universidades.
- [ ] Proveedor del correo (Google o Microsoft): no confirmado. En el prototipo NO se usa OAuth, se verifica por dominio + código enviado al correo (en desarrollo, usar `EMAIL_BACKEND` de consola).
- [ ] Nombre y logo de la plataforma → usar placeholder `NOMBRE_PLATAFORMA` en settings/templates.
- [ ] Precio de la suscripción mensual y anual → constante configurable, no hardcodear.

## 10. Referencia: requerimientos completos (versión escalable)

Fuente: documento de requerimientos (RF-01 a RF-38, RT-01 a RT-30, RS01 a RS10). Resumen de lo que queda **fuera del prototipo** pero debe dejarse la arquitectura preparada:

- OAuth Google/Microsoft con validación de `hd` (hosted domain) y JWT para APIs
- Django REST Framework para integraciones/app móvil
- Stripe o Mercado Pago con webhooks que actualicen el estado de suscripción
- AWS S3 / Cloudinary para multimedia
- Notificaciones en tiempo real (Django Channels)
- Solicitud y agendado de entrevistas
- Panel de administración y reportes/estadísticas (proyectos, estudiantes, empresas, retos, postulaciones)
- Respaldos periódicos, escalabilidad, compatibilidad con Chrome/Firefox/Edge/Safari

## 11. Qué NO hacer

- No agregar tecnologías fuera del stack sin preguntar.
- No implementar cobros reales ni integrar pasarelas en el prototipo.
- No exponer correo/teléfono de estudiantes.
- No bloquear a empresas informales sin RFC.
- No hardcodear dominios, precios ni nombre de la plataforma.
- No trabajar en negocios/marketing/finanzas (otro equipo) ni gastar tiempo en estilos visuales.
- No dejar de registrar el uso de IA en `docs/AI_LOG.md` (omitirlo descalifica).
- No subir secretos, matrículas ni correos reales de personas al repo o a los documentos de entrega.
- No dejar tareas críticas (despliegue, video, documentación) para después de las 04:00 del 1 de diciembre.
- No confiar en validaciones solo de frontend.