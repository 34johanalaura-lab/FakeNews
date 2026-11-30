FAKENEWS + DETECTOR DE IMÁGENES IA (SIGHTENGINE)
================================================

IMPORTANTE
- La detección de imágenes se realiza enviando el archivo a Sightengine.
- No subas fotos privadas, documentos, rostros de personas que no hayan dado permiso ni contenido sensible.
- La puntuación es una estimación, NO una certeza.
- No compartas tus claves API ni las pegues en chats.
- Este prototipo conecta detección de IA para IMÁGENES. Los videos siguen en revisión contextual.

PASO 1. Crear cuenta y obtener claves
1. Abre https://dashboard.sightengine.com/signup
2. Revisa los términos con tu madre, padre o adulto responsable antes de aceptar y crear la cuenta.
3. En el panel busca la sección API keys.
4. Copia API User y API Secret para colocarlos SOLO en el archivo .env de tu computadora.
   No los envíes por WhatsApp, correo ni chat.

PASO 2. Preparar la carpeta
1. Instala Python 3 si no lo tienes.
2. Abre la carpeta FakeNews_Sightengine.
3. En la carpeta, crea una copia de .env.example y nómbrala .env.
4. Abre .env con Bloc de notas y reemplaza los textos de ejemplo por tus claves reales.
5. Guarda el archivo. NO lo compartas ni lo subas a internet.

PASO 3. Instalar dependencias
En Windows:
1. Abre la carpeta.
2. Haz clic en la barra de dirección del Explorador, escribe cmd y presiona Enter.
3. En la ventana negra escribe:
   py -m pip install -r requirements.txt
   Si no funciona, prueba:
   python -m pip install -r requirements.txt

PASO 4. Iniciar FakeNews
En esa misma ventana escribe:
   py app.py
(o python app.py)
Debe aparecer una dirección local parecida a http://127.0.0.1:5000

PASO 5. Abrir el sitio
Abre tu navegador y entra a:
   http://127.0.0.1:5000

Prueba primero con imágenes de ejemplo que no sean privadas.
Para cerrar el servidor, vuelve a la ventana negra y presiona Ctrl + C.

SI ALGO FALLA
- "Faltan las credenciales": revisa que el archivo se llame exactamente .env y que las claves estén completas.
- "No fue posible conectar": revisa internet.
- "No pudo procesar": revisa que la cuenta tenga acceso al modelo genai y que no se haya agotado el límite gratuito.
- No pongas las claves directamente dentro del HTML ni de app.py.

LÍMITES DEL PROTOTIPO
- El modelo genai analiza contenido visual y devuelve ai_generated entre 0 y 1.
- FakeNews convierte ese valor a porcentaje de confianza estimada.
- Los rangos de señal baja/intermedia/alta usados en la interfaz son orientativos y configurados por este prototipo; no son umbrales oficiales de Sightengine.
- Una puntuación baja NO demuestra que una imagen sea real. Una puntuación alta tampoco constituye prueba definitiva.
