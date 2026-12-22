# 🌱 AgroCheck

### Plataforma inteligente de trazabilidad alimentaria y monitoreo de riesgos ambientales

AgroCheck es un proyecto de agrotecnología (AgTech) que busca mejorar la transparencia alimentaria mediante el uso de inteligencia artificial, trazabilidad digital y geolocalización.

Su objetivo es facilitar el acceso a información sobre la procedencia de frutas y verduras, antecedentes ambientales de las zonas agrícolas y resultados de análisis de laboratorio disponibles.

## 🎯 Objetivo

Desarrollar una plataforma web y móvil que permita identificar alimentos, consultar su trazabilidad y acceder a información ambiental y sanitaria asociada a sus lotes de producción.

## ✨ Funcionalidades principales

- 📷 Reconocimiento visual de alimentos mediante inteligencia artificial.
- 📱 Lectura de códigos QR para consultar lotes de producción.
- 🌾 Registro de productores, predios y cosechas.
- 🗺️ Visualización de alertas ambientales georreferenciadas.
- 🧪 Consulta de análisis de laboratorio asociados a lotes.
- 👥 Gestión de usuarios y roles.

## 🥬 Alimentos considerados para el reconocimiento

- Lechuga.
- Tomate.
- Manzana.
- Zanahoria.
- Espinaca.

## 🛠️ Tecnologías propuestas

| Componente | Tecnología |
|---|---|
| Frontend web | React + TypeScript |
| Aplicación móvil | React Native + Expo |
| Backend | Python + FastAPI |
| Base de datos | PostgreSQL + PostGIS |
| Inteligencia artificial | Visión computacional |
| Control de versiones | Git + GitHub |

## 📁 Estructura del proyecto

```text
AgroCheck/
├── docs/
├── frontend/
├── mobile/
├── backend/
├── database/
├── ai/
├── assets/
├── README.md
└── .gitignore
```

## 🔒 Consideraciones importantes

El reconocimiento por imágenes identifica categorías de alimentos, pero no detecta contaminantes químicos ni metales pesados.

Las alertas ambientales representan antecedentes geográficos y no confirman la contaminación de un alimento específico. Para ello se requieren resultados válidos de análisis de laboratorio asociados al lote.

## 📌 Estado del proyecto

**Fase actual:** Definición y documentación del proyecto.

AgroCheck se encuentra en desarrollo como proyecto académico, con posibilidad de evolucionar hacia una solución de aplicación real.

## 👨‍💻 Autor

**Vicente Soto Valladares**  
Estudiante de Ingeniería en Informática  
Chile