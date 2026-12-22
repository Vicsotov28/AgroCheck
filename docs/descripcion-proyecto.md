# AgroCheck

## Plataforma inteligente de trazabilidad alimentaria y monitoreo de riesgos ambientales

**Autor:** Vicente Soto Valladares  
**País:** Chile  
**Categoría:** Agrotecnología (AgTech)

### 1. Descripción general

AgroCheck es una plataforma tecnológica compuesta por una aplicación web y una aplicación móvil, orientada a mejorar la transparencia y el acceso a información sobre la procedencia de frutas y verduras.

El sistema permitirá a los consumidores identificar alimentos mediante fotografías o códigos QR, consultar información sobre sus productores, predios y lotes de producción, y visualizar antecedentes ambientales relacionados con las zonas agrícolas de origen.

Además, integrará herramientas de inteligencia artificial para el reconocimiento visual de cinco tipos de alimentos: lechuga, tomate, manzana, zanahoria y espinaca.

### 2. Problema que busca resolver

Actualmente, los consumidores pueden tener dificultades para acceder a información clara sobre el origen de los alimentos que compran y sobre los antecedentes ambientales de las zonas donde fueron producidos.

AgroCheck busca abordar esta problemática centralizando información de trazabilidad, alertas ambientales y análisis de laboratorio disponibles, facilitando una consulta sencilla y comprensible.

### 3. Solución propuesta

La plataforma ofrecerá las siguientes funcionalidades:

- Reconocimiento de alimentos mediante fotografías.
- Lectura de códigos QR asociados a lotes de producción.
- Consulta manual de alimentos y su procedencia.
- Registro de productores, predios y lotes agrícolas.
- Visualización de alertas ambientales georreferenciadas.
- Consulta de resultados de análisis de laboratorio asociados a lotes.
- Panel de administración para gestionar la información.

### 4. Consideraciones de seguridad y confiabilidad

El reconocimiento mediante fotografías tendrá como finalidad identificar visualmente el tipo de alimento. No permitirá detectar metales pesados, sustancias químicas ni confirmar la contaminación de un producto.

Las alertas ambientales entregarán información contextual sobre una zona geográfica y no demostrarán por sí solas que un alimento específico está contaminado.

La confirmación de condiciones sanitarias dependerá de resultados de análisis de laboratorio válidos y asociados al lote correspondiente.

### 5. Tecnologías propuestas

- **Frontend web:** React y TypeScript.
- **Aplicación móvil:** React Native y Expo.
- **Backend:** Python y FastAPI.
- **Base de datos:** PostgreSQL y PostGIS.
- **Inteligencia artificial:** modelo de visión computacional.
- **Control de versiones:** Git y GitHub.

### 6. Objetivo del proyecto

Desarrollar una solución multiplataforma que integre inteligencia artificial, trazabilidad alimentaria y geolocalización para facilitar el acceso a información sobre la procedencia de frutas y verduras, junto con antecedentes ambientales y sanitarios disponibles.