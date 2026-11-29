import os
import discord
import csv
from discord.ext import commands

#sets up the intents of the discord bot (what the bot is able to see on discord)
intents = discord.Intents.default()
intents.message_content = True

#initializes the bot with the previous intents
bot = commands.Bot(command_prefix="!", intents=intents)

#creates a folder for the recipes on the computer running the bot
os.makedirs("factorio_discord_bot_recipe", exist_ok=True)

#syncronizes bot with discord
@bot.event
async def on_ready():
  await bot.tree.sync()

#command to send the bot the updated csv file of recipes.
@bot.tree.command(name="update",description="update the bot to have the current csv file of recipes")
async def update(interaction: discord.Interaction, file: discord.Attachment):

  #checks if the file is a csv file named recipes.csv.
  if not file.filename.endswith("recipes.csv"):
    await interaction.response.send_message("Correct Format: /update recipes.csv")
    return

  #creates a path to the "Factorio_bot_recipe" folder and saves the recipes csv using it
  file_path = os.path.join("factorio_discord_bot_recipe", file.filename)
  await file.save(file_path)
  await interaction.response.send_message("Saved File")

#command that goes through all of recipes.csv and lists the name of all items
@bot.tree.command(name="getallitems",description="returns all names of recipes the bot has saved")
async def getallItems(interaction: discord.Interaction):

  #creates a file path to recipes.csv and checks that the path is found
  file_path = os.path.join("factorio_discord_bot_recipe", "recipes.csv")
  if not os.path.exists(file_path):
    await interaction.response.send_message("Couldn't find recipes.csv")
    return

  #opens the file and sends all of the recipe names
  with open(file_path, mode="r", encoding="utf-8") as recipes_file:
      reader = csv.reader(recipes_file)
      await interaction.response.send_message("Recipes")
      message = ""
      i = 0
      for row in reader:
        if ( i == 5):
          await interaction.followup.send(message)
          message = ""
          i = 0
        if (row[0].find("recycling") == -1):
          message = message + row[0] + "\n"
          i = i+1
      await interaction.followup.send(message)

#command to calculate how many buildings are required to make a number of items/second based on user input item, speed, and number
@bot.tree.command(name="calculateitem", description="calculates the number of buildings required to craft a number of items/second")
async def calculateitem(interaction: discord.Interaction, item: str, speed: float, numberofitems: float):
  #creates a file path to recipes.csv and checks that the path is found
  file_path = os.path.join("factorio_discord_bot_recipe", "recipes.csv")
  if not os.path.exists(file_path):
    await interaction.response.send_message("Couldn't find recipes.csv")
    return

  #opens the file and checks for the item in the recipe list
  with open(file_path, mode="r", encoding="utf-8") as recipes_file:
      reader = csv.reader(recipes_file)
      await interaction.response.send_message("Recipes")
      for row in reader:
        num = 0.0
        if ((row[0][row[0].find("Products:"):row[0].find("Ingredients:")].find(" " + item + " ") > -1) and row[0].find("recycling") == -1):
          info = row[0].split()
          message = "In order to make " + str(numberofitems) + " per second using " + info[0] + " you will need "
          i = 1
          while(info[i].find("Ingredient") == -1 and i < len(info)):
                if (info[i] == item):
                  message = message + str((numberofitems*float(info[len(info)-1]))/(float(info[i+1])*speed)) + " buildings"
                i = i+1
          await interaction.followup.send(message)

#gets the recipes that contain the item
@bot.tree.command(name="findrecipe", description="finds all recipes that produce a given item")
async def findrecipe(interaction: discord.Interaction, item: str):
  #creates a file path to recipes.csv and checks that the path is found
  file_path = os.path.join("factorio_discord_bot_recipe", "recipes.csv")
  if not os.path.exists(file_path):
    await interaction.response.send_message("Couldn't find recipes.csv")
    return

  #opens the file and looks through all rows for the item printing the recipes found
  await interaction.response.send_message("Recipes")
  with open(file_path, mode="r", encoding="utf-8") as recipes_file:
      reader = csv.reader(recipes_file)
      for row in reader:
        if ((row[0][row[0].find("Products:"):row[0].find("Ingredients:")].find(" " + item + " ") > -1)):
          await interaction.followup.send(row[0])

#REPLACE "Bot Token" WITH YOUR DISCORD BOTS SECRET TOKEN
bot.run("Bot Token")
