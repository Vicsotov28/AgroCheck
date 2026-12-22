# Requisitos funcionales de AgroCheck

## 1. Introducción

Este documento describe las funcionalidades que deberá ofrecer AgroCheck para cumplir con los objetivos del proyecto. Los requisitos se organizan por módulos del sistema.

## 2. Gestión de usuarios

- **RF-01:** El sistema deberá permitir el registro de nuevos usuarios.
- **RF-02:** El sistema deberá permitir iniciar y cerrar sesión.
- **RF-03:** El sistema deberá permitir gestionar perfiles según el rol del usuario.
- **RF-04:** El sistema deberá diferenciar tres roles: consumidor, productor y administrador.

## 3. Reconocimiento de alimentos

- **RF-05:** El usuario deberá poder seleccionar o capturar una fotografía de un alimento.
- **RF-06:** El sistema deberá procesar la imagen mediante un modelo de visión computacional.
- **RF-07:** El sistema deberá identificar las siguientes categorías: lechuga, tomate, manzana, zanahoria y espinaca.
- **RF-08:** El sistema deberá mostrar el resultado del reconocimiento y su nivel de confianza cuando esté disponible.
- **RF-09:** Si el sistema no reconoce el alimento con suficiente confianza, deberá informar que no pudo identificarlo.

## 4. Trazabilidad alimentaria

- **RF-10:** El sistema deberá permitir escanear códigos QR asociados a lotes de producción.
- **RF-11:** El sistema deberá permitir consultar manualmente la información de un lote.
- **RF-12:** El sistema deberá mostrar información del productor y del predio asociado al lote.
- **RF-13:** El sistema deberá mostrar información disponible sobre el alimento, su fecha de cosecha y procedencia.
- **RF-14:** El sistema deberá permitir a los productores registrar y actualizar información de sus predios y lotes, según sus permisos.

## 5. Monitoreo ambiental

- **RF-15:** El sistema deberá mostrar alertas ambientales asociadas a ubicaciones geográficas.
- **RF-16:** El sistema deberá permitir visualizar las alertas en un mapa.
- **RF-17:** Cada alerta deberá incluir su categoría, ubicación, fecha y fuente de información cuando esos datos estén disponibles.
- **RF-18:** El sistema deberá indicar que las alertas representan antecedentes de una zona y no una confirmación de contaminación de un alimento específico.

## 6. Análisis de laboratorio

- **RF-19:** El sistema deberá permitir registrar resultados de análisis de laboratorio asociados a lotes.
- **RF-20:** El sistema deberá permitir consultar los resultados disponibles de cada lote.
- **RF-21:** Los resultados deberán incluir información del análisis, fecha, laboratorio y estado de validación cuando corresponda.
- **RF-22:** El sistema no deberá presentar como confirmado ningún resultado que no cuente con respaldo válido.

## 7. Administración

- **RF-23:** El administrador deberá poder gestionar usuarios y sus roles.
- **RF-24:** El administrador deberá poder gestionar registros de alimentos, productores, predios y lotes.
- **RF-25:** El administrador deberá poder gestionar alertas ambientales y resultados de laboratorio.
- **RF-26:** El sistema deberá mantener controles de acceso para proteger las operaciones administrativas.

## 8. Requisitos generales de funcionamiento

- **RF-27:** La información de trazabilidad deberá estar disponible tanto en la plataforma web como en la aplicación móvil.
- **RF-28:** El sistema deberá validar los datos ingresados antes de almacenarlos.
- **RF-29:** El sistema deberá informar al usuario cuando no exista información disponible para una consulta.
- **RF-30:** El sistema deberá proteger las operaciones mediante autenticación y permisos según el rol.