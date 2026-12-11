# Política de privacidad — PopSay

Última actualización: 11 de diciembre de 2026

**Qué datos se procesan.** Sólo el texto que vos seleccionás y pedís pronunciar. PopSay no tiene cuentas, analítica ni publicidad, y no vende ni comparte información.

## App portable de Windows

- **Todo pasa en tu computadora.** La voz, el fonemizador y el diccionario IPA viajan dentro del programa. La app no se conecta a internet.
- **Portapapeles.** Para leer una selección de otro programa, la app simula Ctrl+C, lee el texto y vuelve a poner en el portapapeles lo que había antes (texto, texto con formato, imágenes o archivos). No guarda ni envía lo que había copiado.
- **Qué guarda, junto al programa:**
  - `data/settings.json`: tus ajustes (acento, voz, velocidad, tema, tamaño de la burbuja).
  - `data/cache`: el audio de lo que ya escuchaste, hasta 64 MB, para repetirlo al instante. Borrar esa carpeta lo elimina.
  - `data/log.txt`: un registro técnico para diagnosticar errores. Anota cuántos caracteres se pronunciaron, no el texto.

## Extensión de Chrome / Edge

- **Voz incluida (opción por defecto).** La voz y la transcripción se generan dentro del navegador. El texto no sale de tu computadora.
- **Voces del sistema (opcional).** El texto se pasa a la API de voz del navegador (`chrome.tts`). Algunas voces "online" del navegador o del sistema operativo pueden enviarlo a su proveedor (Google o Microsoft), según sus propias políticas.
- **Backend propio (opcional).** Sólo si lo configurás en Ajustes › Motor: el texto se envía a ese servidor, que lo manda al proveedor de voz que tenga configurado (Azure, OpenAI o ElevenLabs). El backend de este repositorio puede guardar en caché el audio generado (clave: hash del texto) hasta 30 días.
- **Qué guarda.** Tus ajustes, en `chrome.storage.sync` del navegador.

**Contacto.** Abrí un issue en el repositorio del proyecto.
