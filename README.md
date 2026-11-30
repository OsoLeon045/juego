# ♻️ Bot de Discord contra la contaminación

Un bot de Discord escrito en Python que ayuda a las personas a **aprender a reciclar** y a **reducir su impacto ambiental**, directamente desde su servidor.

## Descripción

El bot responde a comandos con el prefijo `!` y ofrece información útil y fácil de entender:

- **`!reciclar <material>`**: indica en qué contenedor se recicla un material (`papel`, `plastico`, `vidrio`, `metal`) y avisa cuando un material (como pañales, pilas o neumáticos) no se puede reciclar.
- **`!ideas`**: devuelve una idea al azar para reducir la contaminación (transporte público, reducir plásticos, plantar árboles, ahorrar energía, etc.).

Está construido con [discord.py](https://discordpy.readthedocs.io/) y la extensión `discord.ext.commands`.

## Capturas de pantalla

![Comando !reciclar](docs/reciclar.png)
![Comando !ideas](docs/ideas.png)

> Reemplaza estas rutas con tus propias capturas (por ejemplo, en una carpeta `docs/`).

## Instalación

1. Clona el repositorio:
   ```bash
   git clone https://github.com/TU_USUARIO/TU_REPO.git
   cd TU_REPO
   ```
2. Instala las dependencias:
   ```bash
   pip install discord.py
   ```
3. Crea tu bot en el [Discord Developer Portal](https://discord.com/developers/applications), activa los *Privileged Gateway Intents* (**Message Content** y **Server Members**) y copia el token.
4. Guarda el token como variable de entorno (**nunca lo subas al repositorio**):
   ```bash
   export DISCORD_TOKEN="tu_token_aqui"
   ```
5. Ejecuta el bot:
   ```bash
   python contaminacion_bot.py
   ```

## Uso

```
!reciclar papel
!reciclar pañal
!ideas
```

## Contribuir

¡Las contribuciones son bienvenidas! Puedes abrir un *issue* con ideas (nuevos materiales, nuevos comandos) o enviar un *pull request*.

## Licencia

Este proyecto está bajo la licencia MIT. Consulta el archivo [LICENSE](LICENSE) para más detalles.
