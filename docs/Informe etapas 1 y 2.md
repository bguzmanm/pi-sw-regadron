## Introducción
### Contextualización del Proyecto

En el sector agrícola actual, la eficiencia y la capacidad de reacción ante eventualidades de campo son determinantes para garantizar la productividad y sostenibilidad operacional. El proyecto **Regadron** consiste en el desarrollo de una plataforma autónoma de monitoreo agrícola que integra el uso de Vehículos Aéreos No Tripulados (drones) e Inteligencia Artificial (Visión por Computadora). La solución combina la automatización de vuelos de captura de datos en terreno con el procesamiento centralizado de imágenes para transformar datos crudos en recomendaciones claras y accionables.
### Motivación

La principal motivación del proyecto radica en resolver las ineficiencias críticas del monitoreo agrícola tradicional. Actualmente, las inspecciones en terreno se realizan de manera manual recorriendo hectáreas a pie, un proceso lento que retrasa la detección de anomalías críticas como plagas, enfermedades y estrés hídrico invisible al ojo humano. Cuando estos problemas son identificados visualmente, el daño suele ser irreversible y genera costos operativos y pérdidas económicas altamente elevadas. **Regadron** nace de la necesidad de pasar de un enfoque reactivo a uno preventivo, permitiendo a los agricultores tomar decisiones oportunas e inteligentes basadas en evidencia técnica antes de que la pérdida económica se consuma.
### Objetivos del Proyecto
#### Objetivo General
 Desarrollar una plataforma tecnológica autónoma de monitoreo basada en drones e Inteligencia Artificial que reduzca en un 20% las pérdidas operativas agrícolas mediante la detección temprana de anomalías en los cultivos. 
#### Objetivos Específicos
 
1. Implementar un módulo de gestión de vuelos autónomos para drones que ejecute rutas predefinidas y capture imágenes georreferenciadas sin requerir pilotaje manual.
	
2. Integrar un modelo de Inteligencia Artificial enfocado en visión por computadora para la identificación e inferencia automatizada de plagas y estrés hídrico en las parcelas monitoreadas.
	
3. Construir un sistema de alertas tempranas en tiempo real y un panel de control (dashboard) de visualización centralizada que entregue notificaciones de criticidad y ubicación exacta a los usuarios.
	
4. Validar la efectividad del producto mínimo viable (MVP) mediante un piloto de pruebas de 8 semanas con agricultores reales en la Región del Maule.
##  Descripción del problema a abordar

### Identificación del Problema

En la gestión agrícola tradicional, la supervisión de los cultivos se lleva a cabo mediante un esquema de **inspección manual en terreno**. Este proceso requiere que los agricultores o inspectores recorran extensas hectáreas a pie para verificar visualmente la salud de las plantas.

Este enfoque presenta limitaciones críticas:
1. **Lentitud operativa y falta de cobertura:** Recorrer grandes extensiones de terreno consume demasiado tiempo, lo que impide un monitoreo frecuente y completo de toda la superficie.
	
2. **Detección tardía de plagas y enfermedades:** Cuando una plaga o brote infeccioso se vuelve visible al ojo humano desde el suelo, la infestación suele estar avanzada.
	
3. **Invisibilidad de deficiencias fisiológicas (Estrés hídrico):** El ojo humano no puede percibir tempranamente el estrés hídrico ni las variaciones nutricionales o de clorofila antes de que la planta muestre signos físicos de marchitamiento o daño irreversible.

### A quién Afecta (Organización y Usuarios Objetivos)

El problema afecta de manera directa e indirecta a los siguientes actores clave del sector agrícola y ambiental:

- **Agricultores y Agrónomos de Campo (Usuario Principal):** Quienes sufren la sobrecarga de trabajo físico y carecen de herramientas de diagnóstico preventivo, obligándolos a reaccionar cuando el cultivo ya está dañado.
    
- **Empresas y Administradores Agrícolas (Organización):** Organizaciones agrícolas cuya rentabilidad se ve comprometida por el rendimiento reducido de sus cosechas y el uso ineficiente de sus recursos.
    
- **Sectores Adyacentes (Municipalidades e Industria):** Gobiernos locales e industrias que gestionan grandes extensiones territoriales o recursos hídricos comunales sin contar con información georreferenciada en tiempo real.

### Impacto Operativo y Económico

La incapacidad de anticipar los problemas en terreno genera consecuencias de alto impacto:

- **Pérdidas Económicas Elevadas:** La reacción tardía frente a plagas o sequías parciales deriva en la pérdida parcial o total de la producción por hectárea.
    
- **Altos Costos Operativos y Desperdicio de Recursos:** Al no disponer de datos precisos sobre los sectores específicos afectados, la aplicación de pesticidas, fertilizantes y agua de riego se realiza de forma masiva e ineficiente en todo el predio, incrementando drásticamente los costos de insumos.
    
- **Impacto Ambiental:** El uso reactivo e indiscriminado de agroquímicos sobre grandes áreas afecta la calidad del suelo y los acuíferos locales.

En resumen, la falta de datos oportunos y accionables transforma la gestión agrícola en un proceso **reactivo y costoso**, en lugar de ser un proceso **preventivo e inteligente**.

## Épicas e Historias de Usuario

Basándonos en la planificación y la priorización del proyecto **REGADRON** expuestas en el documento elaborado en la signatura de "Desarrollo de Aplicaciones con Métodos Ágiles", la **Primera Épica** debe abarcar el núcleo funcional (_Core MVP_) que corresponde a la **Fase 1 (Meses 0-4)**.

### [[Épica 1 Gestión Autónoma de Vuelos y Monitoreo Inicial de Cultivos|Épica 1: Gestión Autónoma de Vuelos y Monitoreo Inicial de Cultivos]]

#### Descripción Breve

Desarrollar la infraestructura base para la automatización de vuelos de drones y el procesamiento primario de datos con Inteligencia Artificial, permitiendo capturar información del campo y emitir las primeras alertas tempranas hacia los usuarios (agricultores) sin intervención manual de pilotaje.
#### Objetivo de Negocio

Iniciar la reducción de pérdidas operativas en el sector agrícola mediante la sustitución del recorrido manual en terreno por inspecciones autónomas y detección oportuna de anomalías.
#### Historias de Usuario Incluidas (Backlog Inicial)

Esta épica agrupa las historias clave priorizadas para la primera fase:

- **[[HU01 - Gestión de vuelos autónomos]]:** Configuración y ejecución de rutas de vuelo predefinidas sin control manual.
- **HU02 - IA de detección de plagas/anomalías:** Algoritmo básico de IA para la identificación de anomalías y estrés en cultivos a partir de las imágenes capturadas.
- **HU03 - Sistema de alertas tempranas:** Generación e envío de notificaciones automáticas en tiempo real al usuario ante hallazgos críticos.
#### Criterios de Aceptación de la Épica

1. El dron debe ser capaz de despegar, recorrer la ruta programada y aterrizar de manera 100% autónoma.
2. El modelo inicial de IA debe procesar las imágenes del vuelo y detectar al menos un tipo de anomalía/estrés hídrico o plaga con un margen razonable de precisión.
3. El sistema debe emitir una notificación automática cuando se detecte un problema en la parcela monitoreada.
4. La solución debe ser funcional para ser validada durante el piloto de 8 semanas en la Región del Maule.
### Historias de Usuario

#### 1. HU01: Gestión y Optimización de Vuelos Autónomos

- **Como:** Agricultor o administrador de campo.    
- **Quiero:** Configurar y ejecutar rutas de vuelo autónomas optimizadas energéticamente para el dron.
- **Para:** Monitorear extensas áreas de cultivo sin recorridos manuales y minimizando la huella de carbono y el consumo de batería.
##### Criterios de Aceptación

- **Escenario 01: Configuración exitosa de ruta optimizada**    
    - **Dado** que el agricultor ha delimitado el polígono de la parcela en la interfaz gráfica
    - **Y** ha seleccionado la restricción de autonomía de batería disponible del dron
    - **Cuando** solicita la generación de la ruta de monitoreo
    - **Entonces** el sistema ejecuta el algoritmo de optimización combinatoria (VRP/TSP)
    - **Y** despliega la trayectoria que minimice la distancia y el consumo energético en 5 segundos o menos.
- **Escenario 02: Despegue y ejecución autónoma segura**
    - **Dado** que la ruta optimizada ha sido cargada al dron y los sensores telemétricos marcan estado "OK"
    - **Cuando** el usuario presiona el comando "Iniciar Misión"
    - **Entonces** el dron despega y recorre la trayectoria de forma 100% autónoma sin intervención manual
    - **Y** transmite el avance en tiempo real al panel de control.
##### Mapeo Atributos de Calidad (ISO/IEC 25010)

- **Adecuación Funcional (Completitud/Corrección):** Cálculo preciso de trayectoria óptima (VRP/TSP) y ejecución autónoma del plan de vuelo sin desvíos manuales.
- **Eficiencia de Desempeño (Comportamiento Temporal y Recursos):** Generación de ruta en en ‭$t \le 5\text{ s}$ ‬‭‬‭‬ y reducción explícita del consumo de batería y huella de carbono ($\text{CO}_2\text{eq}$‬‭‬).
- **Fiabilidad (Tolerancia a Fallos):** Validación telemétrica previa al despegue para garantizar la ejecución segura de la misión.

#### 2. HU02: IA de Detección Inicial de Plagas y Anomalías

- **Como:** Agricultor o agrónomo responsable del campo.    
- **Quiero:** Que el sistema procese automáticamente las imágenes del vuelo mediante un modelo de visión por computadora que detecte anomalías y determine la ubicación óptima de inferencia (Edge vs. Cloud).
- **Para:** Identificar tempranamente plagas y deficiencias de riego con alta precisión técnica, optimizando el tiempo de procesamiento y el consumo energético sin generar falsas alarmas costosas.
##### Criterios de Aceptación (Formato BDD)

- **Escenario 01: Evaluación de Inferencia e Identificación de Anomalías (Precisión de IA).**
    - **Dado** que la secuencia de imágenes georreferenciadas de la parcela ha sido cargada tras el vuelo.
    - **Y** el modelo de visión por computadora (YOLO/KNN) ha sido inicializado.
    - **Cuando** el sistema ejecuta el análisis automático de las imágenes.
    - **Entonces** la IA detecta e identifica plagas o estrés hídrico alcanzando una Precisión $P \ge 85\%$‬‭‬‭‬, un Recall ‭$R \ge 80\%$ y un marcador ‭$F1\text{-Score} \ge 0.82$.‬‭‬‭‬
    - **Y** la delimitación visual de la anomalía en la imagen registra una Intersección sobre Unión (‭$\text{IoU} \ge 0.70$) con respecto al patrón de referencia.
    
- **Escenario 02: Asignación Adaptativa de Inferencia (Energy-Aware Scheduling / Edge vs Cloud).**
    - **Dado** que se debe procesar un volumen masivo de imágenes de un vuelo de alta resolución.
    - **Cuando** el controlador de IA evalúa la conectividad de red disponible y el nivel de batería restante.       
    - **Entonces** decide automáticamente si la inferencia se ejecuta localmente en el dispositivo Edge (menor latencia) o en la Nube (menor consumo en el dron).
    - **Y** completa el procesamiento con un tiempo promedio de inferencia no superior a 3 segundos por hectárea analizada.
    
- **Escenario 03: Retroalimentación y Clasificación de Falsos Positivos.**
    - **Dado** que la IA ha generado un mapa de hallazgos con un nivel de confianza ‭$\ge 75\%$.
    - **Cuando** el agrónomo revisa la anomalía delimitada en la plataforma.
    - **Entonces** el sistema le permite clasificar el hallazgo como "Verdadero Positivo" o "Falso Positivo".
    - **Y** registra esta retroalimentación en la base de datos para el reentrenamiento y mejora continua del modelo.

##### Mapeo Atributos de Calidad (ISO/IEC 25010)

- **Adecuación Funcional (Exactitud):** Garantía de métricas de desempeño de IA (‭$P \ge 85\%$‬‭‭‬, $R \ge 80\%$, $F1 \ge 0.82$, $\text{IoU} \ge 0.70$‭‬).
- **Eficiencia de Desempeño (Utilización de Recursos):** Balanceo inteligente de carga (_Energy-Aware Scheduling_) para optimizar el cómputo entre Edge y Cloud en ‭$t \le 3\text{ s/ha}$‬‭‬‭‬.
- **Mantenibilidad (Capacidad de Modificación/Capacidad de Prueba):** Reutilización de retroalimentación de falsos positivos para el reentrenamiento iterativo del modelo
#### 3. HU03: Sistema de Alertas Tempranas

- **Como:** Agricultor o encargado de operaciones.
- **Quiero:** Recibir notificaciones automáticas e inmediatas en mi dispositivo móvil o panel web cuando la IA detecte un problema crítico en una parcela.
- **Para:** Tomar decisiones inteligentes y focalizadas en terreno (como aplicar riego o pesticida localizado), reduciendo las pérdidas operativas antes de que el daño en el cultivo sea irreversible.
##### Criterios de Aceptación (Formato BDD)

- **Escenario 01: Generación y Despacho Inmediato de la Alerta**
    - **Dado** que la IA ha concluido el procesamiento e identificado una anomalía crítica con severidad "Alta" o "Media".
    - **Cuando** el sistema registra el hallazgo georreferenciado en la base de datos.
    - **Entonces** el controlador de alertas genera e ingresa la notificación en un tiempo inferior a 10 segundos.
    - **Y** despacha una alerta _push_ a la App Móvil del agricultor y/o correo electrónico configurado.

- **Escenario 02: Contenido Completo y Accionable de la Alerta**    
    - **Dado** que el agricultor recibe la notificación en su dispositivo móvil.
    - **Cuando** abre el detalle de la alerta.
    - **Entonces** la interfaz muestra el tipo de anomalía detectada (plaga o estrés hídrico), el nivel de criticidad, la ubicación geográfica exacta (sector/parcela).        
    - **Y** despliega una recomendación técnica inicial de acción (ej. "Revisar válvula de riego en Sector B3").

- **Escenario 03: Gestión y Trazabilidad del Historial de Alertas**    
    - **Dado** que han sido emitidas múltiples alertas a lo largo de la semana.
    - **Cuando** el usuario ingresa al módulo "Histórico de Alertas" en el Dashboard Web.
    - **Entonces** puede visualizar, filtrar por severidad/fecha y marcar el estado de cada alerta como "Pendiente", "En Atención" o "Resuelta".        
    - **Y** la plataforma actualiza en tiempo real las métricas de respuesta para la trazabilidad operativa del predio.
##### Mapeo Atributos de Calidad (ISO/IEC 25010)

- **Eficiencia de Desempeño (Comportamiento Temporal):** Despacho de notificaciones en tiempo real con latencia de respuesta ‭$t \le 10\text{ s}$.
- **Usabilidad (Comprensibilidad y Operabilidad):** Presentación clara de alertas con georreferenciación precisa y sugerencias accionables para el usuario.    
- **Fiabilidad (Trazabilidad):** Registro de estados y persistencia del historial para asegurar el seguimiento completo de cada incidencia.

## Propuesta de Arquitectura inicial (Conceptual)

### 1. Visión General de la Arquitectura

La arquitectura del sistema **REGADRON** se diseña bajo un enfoque desacoplado, modular y escalable, utilizando el **Patrón de Análisis y Diseño Boundary-Control-Entity (BCE)**. Esta elección responde a la necesidad de separar las interfaces de interacción con los usuarios y dispositivos físicos, de la lógica computacional intensiva de Inteligencia Artificial y Optimización, garantizando la persistencia estructurada de la telemetría y los hallazgos en terreno.

El diseño sigue una arquitectura basada en **Servicios y Microservicios RESTful (API First)**, lo que facilita la interoperabilidad entre las plataformas web/móviles y las estaciones de control de los drones (_Ground Control Station_ - GCS).

### 2. Descomposición de Capas (Patrón BCE)

#### A. Capa de Presentación / Frontera (_Boundary_)
Agrupa todas las interfaces que actúan como punto de entrada y salida entre el mundo exterior (usuarios, sensores, drones) y la plataforma:

- **Panel Web Dashboard (Administración y Agronomía):** Interfaz para la definición de parcelas, configuración de parámetros del algoritmo de optimización, visualización del mapa de calor de anomalías y reentrenamiento del modelo de IA (clasificación de falsos positivos).
    
- **App Móvil Campo (Operaciones en Terreno):** Cliente nativo/híbrido optimizado para consumo eficiente de batería en terreno, responsable de recibir alertas tempranas _push_ con coordenadas geográficas y desplegar recomendaciones de manejo agrícola.
    
- **Interfaz Dron / GCS (Ground Control Station):** Módulo de integración telemétrica mediante protocolos de comunicación (_MAVLink / REST_) para la carga de planes de vuelo optimizados y la transmisión de mosaicos fotográficos georreferenciados.

#### B. Capa de Negocio y Lógica de Dominio (_Control_)

Contiene la inteligencia del sistema y procesa los flujos de datos bajo reglas de negocio estrictas:

- **Controlador de Optimización de Rutas (VRP/TSP):** Módulo de optimización combinatoria que calcula la trayectoria de vuelo de menor distancia y menor consumo energético/batería, considerando restricciones geomorfológicas y autonomía del dron.
    
- **Controlador de Inferencia de IA (Visión por Computadora):** Procesa las imágenes mediante redes neuronales conmutativas (YOLO/KNN) para la detección de plagas y estrés hídrico. Incorpora un motor de **Energy-Aware Scheduling** que decide dinámicamente si la inferencia se procesa en el dispositivo _Edge_ (bordo) o en la Nube según la conectividad y nivel de batería.
    
- **Controlador de Alertas y Notificaciones:** Evalúa la criticidad de las anomalías detectadas (F1\text{-Score} e \text{IoU}) e incita el envío de notificaciones automáticas inmediatas a los usuarios responsables.
    
- **Controlador de Autenticación y Seguridad:** Gestiona el control de acceso basado en roles (RBAC) para asegurar la privacidad e integridad de los datos de los predios agrícolas.

#### C. Capa de Datos y Dominio (_Entity_)

Abstrae y modela la persistencia de la información operacional e histórica:

- **Entidad Parcelas y Terrenos:** Almacena los polígonos delimitados, límites geográficos y propiedades edafoclimáticas del predio.
    
- **Entidad Rutas y Telemetría:** Registra los _waypoints_ optimizados, velocidades de vuelo, consumo energético estimado vs. real y trazas telemétricas.
    
- **Entidad Imágenes y Hallazgos IA:** Almacena la metadata de las capturas, delimitaciones visuales (_bounding boxes_), puntuaciones de confianza e intersección sobre unión (‭$\text{IoU}$).
    
- **Entidad Histórico de Alertas:** Guarda el registro trazable de alertas emitidas, estados de atención (Pendiente, En Atención, Resuelta) y tiempos de respuesta.

### 3. Alineación con los Atributos de Calidad (ISO/IEC 25010)

La arquitectura conceptual propuesta ha sido concebida para satisfacer las metas de rendimiento, confiabilidad y mantenibilidad requeridas:

1. **Eficiencia de Desempeño (Performance Efficiency):**_Performance Efficiency_ La separación del procesamiento intensivo (IA y VRP) en controladores independientes evita la saturación de las interfaces de usuario. El desacoplamiento _Edge/Cloud_ garantiza tiempos de inferencia inferiores a $3\text{ s/ha}$‬‭‬.
    
2. **Mantenibilidad (Maintainability):**_Maintainability_ Al emplear el patrón BCE, las modificaciones en la interfaz de usuario (móvil/web) no impactan la lógica de negocio ni los modelos de IA. Los módulos de IA pueden ser reentrenados e iterados sin alterar la persistencia de datos.
    
3. **Fiabilidad (Reliability):**_Reliability_ Si la capa de red o comunicaciones en terreno falla, las alertas y la telemetría se encolan localmente en la _App Móvil_ o _GCS_ y se sincronizan de forma asíncrona una vez restablecida la conexión.
    
4. **Adecuación Funcional (Functional Suitability):**_Functional Suitability_ La arquitectura asegura que los requerimientos de análisis de precisión (‭$P \ge 85\%$, $R \ge 80\%$‬‭‬‭‬) y despacho de alertas en menos de $10\text{ s}$ se cumplan de manera directa a través de componentes especializados.

### 4. Diagrama de Arquitectura

![[mermaid-diagram-2026-07-23-224449.png]]



```mermaid

graph LR
    subgraph Boundary ["<<Boundary>> Capa de Presentación"]
        C_Web["[<<component>> Panel Web Dashboard]"]
        C_App["[<<component>> App Móvil Campo]"]
        C_GCS["[<<component>> Interfaz Dron GCS]"]
    end

    subgraph Control ["<<Control>> Capa de Negocio"]
        C_Auth["[<<component>> Controlador Autenticación]"]
        C_Opt["[<<component>> Controlador Optimización VRP/TSP]"]
        C_IA["[<<component>> Controlador Inferencia IA]"]
        C_Alerts["[<<component>> Controlador Alertas]"]
    end

    subgraph Entity ["<<Entity>> Capa de Datos"]
        C_DB_Parc[("[(DB) Componente Parcelas]")]
        C_DB_Rut[("[(DB) Componente Rutas y Telemetría]")]
        C_DB_Img[("[(DB) Componente Imágenes e IA]")]
        C_DB_Alt[("[(DB) Componente Histórico Alertas]")]
    end

    subgraph External ["<<Subsystem>> Sistemas Externos"]
        Ext_Dron["[<<external>> Autopilot API Dron]"]
        Ext_Push["[<<external>> Servicio Notificaciones Push]"]
    end

    %% Conexiones con Interfaces Explícitas
    C_Web -->|IAuthAPI| C_Auth
    C_App -->|IAuthAPI| C_Auth
    C_GCS -->|IAuthAPI| C_Auth

    C_Web -->|IControlOptimizacion| C_Opt
    C_GCS -->|IControlOptimizacion| C_Opt

    C_GCS -->|IInferenciaIA| C_IA
    C_Web -->|IInferenciaIA| C_IA

    C_App -->|INotificaciones| C_Alerts
    C_Web -->|IGestionAlertas| C_Alerts

    C_Opt -->|IPersistenciaParcelas| C_DB_Parc
    C_Opt -->|IPersistenciaRutas| C_DB_Rut

    C_IA -->|IPersistenciaRutas| C_DB_Rut
    C_IA -->|IPersistenciaHallazgos| C_DB_Img

    C_Alerts -->|IPersistenciaHallazgos| C_DB_Img
    C_Alerts -->|IPersistenciaAlertas| C_DB_Alt

    C_Opt ..->|MAVLink Protocol| Ext_Dron
    C_Alerts ..->|Push API| Ext_Push


```
