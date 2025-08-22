import random,os,time
#functions
def start():
 global lastItemRoll
 lastItemRoll = 0

#main code
print("-----------------------------------------")
print("Item Luck!")
start()
print("Your last item was recieved",lastItemRoll,"ago.")
print("-----------------------------------------")

#Ideas
# Have a counter that logs the last item roll and the longer time you leave it the better chance you have of getting a better item.