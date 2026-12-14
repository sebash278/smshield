# SMShield

**Plataforma web para la detección multivectorial y explicable de smishing en español para el contexto colombiano**

- **Autor:** Sebastian Hernandez Pinzon
- **Tutor:** Alexander Rueda Dueñas
- **Institución:** Fundación Universitaria Compensar — Facultad de Ingeniería

---

## Descripción del proyecto

El smishing, modalidad de phishing ejecutada mediante mensajes de texto (SMS) para inducir a la víctima a revelar credenciales o a visitar sitios fraudulentos, constituye una de las amenazas más persistentes sobre los usuarios de servicios bancarios, gubernamentales y de mensajería en Colombia. Las herramientas de detección existentes suelen presentar tres limitaciones recurrentes: operan de manera univectorial (analizan únicamente el texto o únicamente el enlace), emiten dictámenes opacos sin justificación comprensible y se entrenan sobre colecciones en inglés que no reflejan los modismos ni las entidades suplantadas en el contexto nacional.

Este repositorio aloja el desarrollo de **SMShield**, una plataforma web de acceso libre orientada al diagnóstico multivectorial y explicable de mensajes SMS sospechosos en español colombiano, sin requerir instalación en el dispositivo del usuario. El trabajo se enmarca en la investigación aplicada en ingeniería de software y ciberseguridad: integra y adapta técnicas consolidadas al contexto local, sin plantear la formulación de algoritmos nuevos. De esta manera, el proyecto aporta a la comunidad académica y científica una implementación documentada y reproducible de integración multivectorial, y a la comunidad social una herramienta gratuita de autodefensa digital y alfabetización preventiva.

---

## Enfoque arquitectónico y parámetros de referencia

El sistema se concibe bajo una arquitectura cliente-servidor desacoplada en la que dos motores operan de forma concurrente sobre cada mensaje ingresado:

1. **Motor de clasificación textual (NLP):** ejecuta normalización léxica, separación de enlaces, enmascaramiento de información personalmente identificable (PII) y filtrado de _stop-words_ conservando términos de presión propios de la ingeniería social. El texto limpio se representa mediante TF-IDF con unigramas y bigramas ($N \in [1, 2]$) y se evalúa con clasificadores supervisados ligeros (Multinomial Naive Bayes y Random Forest) para obtener una puntuación de sospecha léxica $P(\text{texto}) \in [0, 100]$.
2. **Motor forense de infraestructura de URLs:** inspecciona los enlaces extraídos mediante des-acortamiento HTTP asíncrono (con tiempo límite de 2,5 s y degradación controlada), consulta de antigüedad de dominio por WHOIS (alerta crítica cuando $\Delta t < 30$ días), validación de certificados TLS/SSL (X.509) y detección diferenciada de _typosquatting_ (distancia de Levenshtein $1 \le d \le 2$ tras normalización IDNA/Punycode frente a un catálogo canónico de entidades colombianas) y _combosquatting_, generando un puntaje técnico $R(\text{URL}) \in [0, 100]$.
3. **Núcleo de fusión condicional adaptativa:** integra ambas señales en un índice de riesgo global entre 0 y 100, con una latencia objetivo de inferencia inferior a 1000 ms:
   - Cuando el mensaje contiene URL: $\text{Score}_{\text{global}} = 0.45 \cdot P(\text{texto}) + 0.55 \cdot R(\text{URL})$.
   - Cuando el mensaje no contiene URL: $\text{Score}_{\text{global}} = P(\text{texto})$.
   - Escala de riesgo (intervalos semiabiertos): **Bajo** ($< 30$), **Medio** ($30 \le s < 70$) y **Crítico** ($\ge 70$).
4. **Módulo de explicabilidad (XAI):** traduce de forma determinista los hallazgos técnicos a explicaciones en lenguaje natural y recomendaciones preventivas.

---

## Stack tecnológico

- **Backend y API:** Python 3.11+, FastAPI, Uvicorn, Pydantic.
- **Datos y aprendizaje automático:** Pandas, PyArrow, NLTK, Scikit-learn, SciPy, Joblib.
- **Análisis forense de red:** HTTPX, `python-whois`, `Levenshtein`, módulos estándar de TLS/SSL y DNS.
- **Persistencia y caché:** SQLite y caché en memoria LRU con tiempo de vida (TTL).
- **Interfaz web:** HTML5, TailwindCSS y JavaScript nativo.
- **Calidad y despliegue:** Pytest, `pytest-cov`, Docker.

---

## Atribución de datos y citación

El corpus contextualizado del proyecto incorpora como fuente externa principal reportes públicos en español y de Colombia procedentes del conjunto de datos de Agarwal et al. (2025), publicado bajo licencia Creative Commons Attribution 4.0 International (CC-BY-4.0):

> Agarwal, S., Papasavva, A., Suarez-Tangil, G., & Vasek, M. (2025). _Fishing for smishing: Understanding SMS phishing infrastructure and strategies by mining public user reports_. En _Proceedings of the 2025 ACM Internet Measurement Conference (IMC '25)_ (pp. 1–15). ACM. https://doi.org/10.1145/3730567.3764431

**Citación sugerida del proyecto:**

> Hernández-Pinzón, S., & Rueda-Dueñas, A. (2026). _SMShield: Plataforma Web para la Detección de Smishing en Español Mediante Procesamiento de Lenguaje Natural y Diagnóstico Estructural de URLs_. Fundación Universitaria Compensar.
