# Carta animada — guía rápida

## Archivos
- `index.html` — la página (animaciones, no necesitas tocarla).
- `carta.txt` — **tu texto**. Primera línea: `# Título`. Párrafos separados por línea en blanco. Una línea que empiece con `-- ` se muestra como firma.
- `musica.mp3` — **tú debes agregarlo** (la canción). Debe llamarse exactamente así.
- `make_qr.py` — genera `qr.png` desde tu enlace.

## 1. Probarla en tu PC (no abrir con doble clic)
El navegador bloquea la lectura de `carta.txt` desde un archivo local. Usa un servidor temporal:

    cd ruta\de\la\carpeta
    py -m http.server 8000

Abre http://localhost:8000 y prueba el flujo completo.

## 2. Publicar en GitHub Pages
1. Crea cuenta en github.com y un repositorio nuevo (ej. `regalo-7k2x9`; usa un nombre difícil de adivinar). Público, sin README.
2. Instala Git (git-scm.com) si no lo tienes. En la carpeta del proyecto:

       git init
       git add .
       git commit -m "primera version"
       git branch -M main
       git remote add origin https://github.com/TU_USUARIO/NOMBRE_REPO.git
       git push -u origin main

3. En GitHub: **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: main / (root) → Save.**
4. Tras 1–2 minutos tu enlace será: `https://TU_USUARIO.github.io/NOMBRE_REPO/`

## 3. Crear el QR

    py -m pip install "qrcode[pil]"
    py make_qr.py https://TU_USUARIO.github.io/NOMBRE_REPO/

Prueba el QR con tu propio celular antes de dárselo a nadie.

## 4. Para actualizar la carta después

    git add .
    git commit -m "cambios"
    git push

## Notas
- En repos públicos cualquiera con el enlace puede ver la carta y el repositorio (incluido `carta.txt`). Para algo íntimo, no pongas datos sensibles.
- `noindex` evita que Google la indexe, pero no la hace secreta.
