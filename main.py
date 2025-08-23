import random,os,time
#functions
def start(): # Load data on game start
 global lastItemRoll
 global playing 
 playing = True
 lastItemRoll = 0
 return(lastItemRoll)

def newItem(): #Rolls a new item
 pass

def nextItemStats():
 pass

def openInventory():
 pass
def exitGame():
 pass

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
  exitGame()
 else:
  print("Not an option.")

#Ideas
# Have a counter that logs the last item roll and the longer time you leave it the better chance you have of getting a better item.
#Common,Uncommon,rare,epic,legandary,mythic,divine,special,unique.