import random,os,time
from datetime import datetime
#functions
def start(): # Load data on game start
 global lastItemRoll
 global playing 
 global resetCounter
 resetCounter = False
 playing = True
 lastItemRoll = 0
 with open("close.txt") as close:
  lastCloseTime = close.readline(2)
  print(lastCloseTime)


def newItem(): #Rolls a new item
 global resetCounter 
 resetCounter = True

def nextItemStats(): #Gives probability for the next item of each type
 pass

def openInventory(): #Gives player a list of their items
 pass
def exitGame():# Safely closes the game
 with open("close.txt","w") as close:
  close.write("------------------------------\n")
  now = str(datetime.now())
  close.write(now)
  close.write("\n----------------------------\n--")
  close.write("Please don't edit this file as it may affect your probability and ruin the fun of the game.\n")
  close.write("Written by Nightmare - 8/2025\n")
  close.write("------------------------------\n")

#main code
print("-----------------------------------------")
print("Item Luck!")
start()
print("Your last item was recieved",lastItemRoll,"ago.")
print("-----------------------------------------")

while playing == True:
 print("1. Roll Item")
 print("2. Probability Stats")
 print("3. Inventory")
 print("4. Exit game (If you don't use this then no exit time will be saved)")
 sel = input(f"What would you like to do?")
 if sel == "1":
  newItem()
 elif sel == "2":
  nextItemStats()
 elif sel == "3":
  openInventory()
 elif sel == "4":
  if resetCounter  == True:
   exitGame()
  elif resetCounter == False:
   print("The window is safe to close.")
 else:
  print("Not an option.")

#Ideas
# Have a counter that logs the last item roll and the longer time you leave it the better chance you have of getting a better item.
#Common,Uncommon,rare,epic,legandary,mythic,divine,special,unique.
# Rarity equation calculator idea: (daysSince/2) * 1