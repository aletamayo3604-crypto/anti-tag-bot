
# ANTI Tag GO Bot

Bot de Telegram que envía **GO** en un instante aleatorio entre **07:00 y 07:20** (zona `America/New_York`) para iniciar el juego TAG.

## Variables de entorno
- `BOT_TOKEN`  → token de @BotFather
- `CHAT_ID`    → ID del grupo (ej. `-1001234567890`)
- `TZ`         → zona horaria, por defecto `America/New_York`
- `ANNOUNCE`   → `"1"` para anunciar el minuto/segundo elegido antes del GO, `"0"` para no anunciar

## Despliegue rápido

### Render (Worker)
1. Crear **New +** → **Background Worker**.
2. Conectar este repo o subir estos archivos.
3. En **Environment** añadir `BOT_TOKEN`, `CHAT_ID`, `TZ`.
4. Start. El worker corre 24/7 y cada día dispara el GO.

### Replit
1. Crear un Repl de Python.
2. Subir archivos. En **Secrets** agregar `BOT_TOKEN`, `CHAT_ID`, `TZ`.
3. `pip install -r requirements.txt` y ejecutar `python app.py`. Mantener encendido.

### Heroku
1. `heroku create`
2. `heroku buildpacks:add heroku/python`
3. Config Vars: `BOT_TOKEN`, `CHAT_ID`, `TZ`
4. `git push heroku main`
5. `heroku ps:scale worker=1`

## Reglas sugeridas del juego
- Ventana oficial: **07:00–07:20**.
- El bot publica **GO** una vez por día.
- Gana quien escriba **TAG** primero después de **GO**.
- Stake: cada jugador deposita **500 ANTI** en el pozo antes de las 07:00. El custodio paga al ganador.
