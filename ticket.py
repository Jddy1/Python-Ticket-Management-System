#File: ticket.py
#Description: Ticketing System For Assessment
#Author: Kais Mustafa
#Date Created: 24th Oct 2023
#Date Modified:31 Oct 2023

import os
import datetime
os.system("cls")

#Declare and Initialise global variables
availableTickets = 50
ticketPrice = 15.99
ticketsBought = []

#Ask the user to enter the first name and last name
def userName():
    while True:
        fullName = input("Please enter your full name: ")  #Question asking to enter the full name 
        names = fullName.split() #separating the full name
        if (len(names) >= 2):
            firstName = names[0]
            lastName = names[1]
            username = firstName[0].lower() + lastName.lower() #Showing first characters of first name and last name at lower case.
            return username
        else:
            print("Please enter your first name and last name")
    
#display the menu
def displayMenu():
    todaysDate = datetime.date.today()
    print(f"Date : {todaysDate}") 
    name = userName()
    while True:
        import os
        os.system("cls")
        print(f"Username : {name}, Date is {todaysDate}") 
        print("menu: ")
        print("1. Available Tickets")
        print("2. purchase Tickets")
        print("3. List Purchased Tickets")
        print("4. Exit")
        choice = input("Enter your choice: ") # Asking the user to choose from the options
        match choice:
            case "1":
                printAvailableTickets()
            case "2":
                purchaseTickets()
            case "3":
                listTickets()
            case "4":
                print("Goodbye")  
                exit()   
            case _:
                print("Invalid menu option")


def printAvailableTickets():
    os.system("cls")
    print(f"The number of available tickets remaining is: {availableTickets}") #showing the number of available tickets
    input("Wait for user to press Enter...")

def purchaseTickets():
    os.system("cls")
    global availableTickets
    print(f"The number of available tickets remaining is: {availableTickets}") #showing the number of available tickets
    while True:
        name = input("Please enter your name... ") #Asking for the user name
        if (name != ""): break
    
    try:
        numberOfTickets = input("Please enter number of tickets: ") #Asking the user the number of tickets, wants to buy
        tickets = int(numberOfTickets) #keeps the number as an integer
        if (tickets > availableTickets):
            print("The number entered is greater than the number of tickets available.")
            input("please press enter to back to the menu") #pressing Enter takes the user back to the menu
            return 
        availableTickets -= tickets
        addPurchase(name, tickets)
        input("please press enter to back to the menu")
    except ValueError:
        print("Invalid ticket number entered.")
        input("please press enter to back to the menu") #pressing Enter takes the user back to the menu

def addPurchase(name, tickets):
    ticketsBought.append([name, tickets]) #appending variables to array

def listTickets():
    import os
    os.system("cls")
    print("Tickets Purchased") 
    for ticket in ticketsBought:
        ticketValue = float(ticket[1] * ticketPrice) #rounding the number to two decimal places.
        print("Purchaser", ticket[0], "bought", ticket[1], "tickets at a value of", ticketValue)
    input("Wait for user to press Enter...")

def main():
    displayMenu()
if __name__ == "__main__":
    main()