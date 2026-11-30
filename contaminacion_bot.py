import discord
from discord.ext import commands
import random
description = '''Un bot de ejemplo para mostrar la extensión discord.ext.commands.'''
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='!', description=description, intents=intents)
@bot.event
async def on_ready():
    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')
@bot.command()
async def reciclar(ctx, material: str):
    """Informa sobre cómo reciclar un material específico."""
    materiales_reciclables = {
        'papel': 'El papel se puede reciclar en el contenedor azul.',
        'plastico': 'El plástico se puede reciclar en el contenedor amarillo.',
        'vidrio': 'El vidrio se puede reciclar en el contenedor verde.',
        'metal': 'El metal se puede reciclar en el contenedor gris.',
    }
    
    materiales_no_reciclables = {'espejo', 'pañal', 'electrónicos', 'cerámica', 'cartón sucio', 'ropa', 'baterías', 'pilas', 'neumáticos'}
    
    material = material.lower()
    
    if material in materiales_reciclables:
        await ctx.send(materiales_reciclables[material])
    elif material in materiales_no_reciclables:
        await ctx.send('Este material no se puede reciclar.')
    else:
        await ctx.send('Lo siento, no tengo información sobre ese material. Por favor, intenta con papel, plástico, vidrio o metal.')   
    
@bot.command()
async def ideas(ctx):
    """Proporciona ideas para reducir la contaminación."""
    ideas_para_reducir_contaminacion = [
        'Usar transporte público o compartir el coche.',
        'Reciclar y reutilizar materiales.',
        'Reducir el consumo de plástico de un solo uso.',
        'Plantar árboles y cuidar las áreas verdes.',
        'Ahorrar energía apagando luces y aparatos electrónicos cuando no se usen.',
        'Optar por productos locales y sostenibles.',
        'Participar en limpiezas comunitarias de parques y playas.'
    ]
    
    idea = random.choice(ideas_para_reducir_contaminacion)
    await ctx.send(f'Una idea para reducir la contaminación es: {idea}')
bot.run('MTQ5MjU0NjI5OTk3ODA1OTk3OA.GktIC6.pRSHKUJdQ4A95nxBVLgLzwd-ROTwEWo9-Hzw6s')
    
    