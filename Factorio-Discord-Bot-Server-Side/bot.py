import os
import discord
from dotenv import load_dotenv
from discord.ext import commands

#sets up the intents of the discord bot (what the bot is able to see on discord)
intents = discord.Intents.default()
intents.message_content = True

#initializes the bot with the previous intents
bot = commands.Bot(command_prefix="!", intents=intents)

#command to send the bot the updated csv file of recipes.
@tree.command(name="update",discription="update the bot to have the current csv file of recipes")
async def update(interaction: discord.Interaction file: discord.Attachment):
  #checks if the file is a csv file.
  if not file.filename.endswith(".csv")
    await interaction.response.send_message("Correct Format: \update recipes.csv")
    return

  
  
