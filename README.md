# CS193-Factorio-project
Create and personally host a discord bot that can do basic arithmetic using recipes taken from the game factorio, including a way to scrape said recipes from factorio.

The Problem: Organizing Factorio bases with friends can be complex, so having a clear way to communicate what needs to be build and how much of it would be extremely useful.

How It Works: This project is split into two main sections, the in game part and the discord part. The first part is a mod I created which upon loading into the game reads all recipes names in the prototypes table used by the game and reads them into a csv file named recipes.csv. It also reads information that is usefull for calculations, like how many items a recipe uses or produces, or how long a recipe takes.

The second half is the locally run discord bot. The bot uses a script you run in terminal which gives the bot several commands. The most important command is update, which takes a csv file (recipes.csv) as an argument and then saves it onto whatever computer the bot is currently being run on in order to access for all future commands. Once recipes.csv has been run the bot can list all recipes it knows (minus a few I don't find useful to save space) by reading recipes.csv line for line, and it can calculate the number of buildings required to match a certain items/second given by the user. It decides what recipes to look at by going through the csv and seeing what recipes have your preferred item as a product and then using the items output and time to craft to return the number of buildings required.

Tech Stack:
Languages: Lua, Python
Libraries: Factorio API, Discord.py/discord.ext
External Tools: Discord Developer Portal
Data Storage: CSV

Instructions:
1) download the full project from github.
2) take the folder named "discord-bot-in-game" and drag it to the mods folder for factorio (in my case it was in user/USERNAME/appdata/roaming/factorio)
3) load Factorio, check that the game has the mod marked as on in the mods tab, and then load into a game.
4) If not already set up, create a discord bot in discord developer portal and save its Token, then create a link and invite it to the server with message reading active.
5) In your Prefered editor go into the folder named Factorio-Bot-Server-Side then into bot.py and change the text in bot.run() to your token.
6) from here go into terminal, make sure you have python and discord.py downloaded, and then run the bot using >py py.bot
7) from there go to your bot in whatever server it is in and do /update, for the file use the recipes.csv file in the script-output folder in the factorio folder (DO NOT USE THE ONE IN THE Factorio-Bot-Server-Side FOLDER)
8) from there run the bot should be running and you should be free to use whichever commands you want.

Example for calculateitem using factorios base game recipes

/calculateitem steel-plate 1 20
Recipes
In order to make 20.0 per second using steel-plate you will need 320.0 buildings
/calculateitem copper-cable 1 2
Recipes
In order to make 2.0 per second using copper-cable you will need 0.5 buildings

Road Map
Set up folders for factorio Mod [x]
figure out syntax for mod to run [x]
get the mod to write to a csv [x]
get all the data from each recipe in the csv [x]
set up folders for discord bot [x]
figure out basic syntax for discord bot [x]
figure out how to get the bot running/printing [x]
get the bot to access a csv file [x]
get the bot to do math using the values in the csv file [x]
get the bot to do said math with each subsequent ingredient in the recipe []

Demo
https://www.youtube.com/watch?v=v6tSQgjM3Rk

its worth adding that most of the schedule objectives were covered in the process of creating the bot, so I added in the recipe finder function to show that I can handle pull requests.
