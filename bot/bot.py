import discord
import httpx 
import os
from dotenv import load_dotenv
from discord.ext import commands

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
URL = os.getenv('API_URL')

intents = discord.Intents.default()
intents.message_content = True


bot = commands.Bot(command_prefix = "/", intents = intents)

@bot.command(name="add")
async def add_task(ctx, *, arg):
    try:

        if "due:" not in arg:
            await ctx.send("Formato incorrecto. Usa: /add \"titulo\" due:YYYY-MM-DD")
            return
        
        title_part, due_part = arg.split("due:")
        title_part = title_part.strip().strip('"')
        due_part = due_part.strip()

        async with httpx.AsyncClient() as client:
            resp = await client.post(f"{URL}/task/", json={"title": title_part, "due_date": due_part})
            data = resp.json()

        await ctx.send(f"Tarea creada: id: [{data['id']}] | {data['title']} | fecha-limit: {data['due_date']}")
    except Exception as e:
        await ctx.send(f"Error al crear la tarea: {e}")

@bot.command(name="start")
async def in_progress(ctx, arg):
    try:

        id = int(arg)

        async with httpx.AsyncClient() as client:
            resp = await client.put(f"{URL}/task/{id}/start")
        
        if resp.status_code != 200:
            error = resp.json().get("detail", "error desconocido")
            await ctx.send(error)
            return
        
        data = resp.json()
        await ctx.send(f"Tarea marcada como {data['status']} | en la fecha: {data['started_at']}")
    except Exception as e:
        await ctx.send(f"Error al iniciar la tarea: {e}")


@bot.command(name="done")
async def done_task(ctx, arg):
    try:

        id = int(arg)

        async with httpx.AsyncClient() as client:
            resp = await client.put(f"{URL}/task/{id}/done")
        
        if resp.status_code != 200:
            error = resp.json().get("detail", "error desconocido")
            await ctx.send(error)
            return
        
        data = resp.json()
        await ctx.send(f"Tarea marcada como {data['status']} | en la fecha: {data['started_at']}")
    except Exception as e:
        await ctx.send(f"Error al iniciar la tarea: {e}")

@bot.command(name="today")
async def task_today(ctx):
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.get(f"{URL}/task/today")

        data = resp.json()

        def render_section(title, tareas):
            section = f"**{title} ({len(tareas)})**\n"
            if not tareas:
                section += "- No hay tareas\n"
            else:
                for t in tareas:
                    section += (
                        f"- [{t['id']}] {t['title']} "
                        f"(vence: {t['due_date']})\n"
                    )
            return section + "\n"

        message = "**RESUMEN DE TAREAS – HOY**\n\n"

        message += render_section(
            "Tareas en progreso",
            data.get("en_progreso", [])
        )

        message += render_section(
            "Tareas que vencen hoy",
            data.get("vence_hoy", [])
        )

        message += render_section(
            "Tareas próximas",
            data.get("proximas", [])
        )

        await ctx.send(message)

    except Exception as e:
        await ctx.send(f"Error al consultar las tareas: {e}")


bot.run(TOKEN)








