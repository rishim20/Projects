# -*- coding: utf-8 -*-
"""
Currency Converter

By Rishi Mahajan

This program should create a currency converter that takes input from a user of the total money of Canadian dollars(CAD) they want to convert, and the program should keep on
on asking how much money they want to convert their CAD to with 6 different options: US dollar, Euros, Pounds, Indian Rupees, Japanese Yen, and Australian Dollar. The
program should keep track of how much money they have used from their total, each time they convert to a different currency. The program should also get the value of 
each currency compared to 1 CAD from an input file and convert it with the input the user enters for how much the user wants to convert. The final conversion should
be written in an external output file. The program should also be able to highlight certain errors a user can input such as invalid numbers, use of different currencies,
and negative numbers. The program should also be able to take an exit function to end the program and send all of the conversions into the output file. Another
extra option the program should have is that if the user goes over its total, it should end the program and print out a statement that the input can't happen 
due to lack of funds.
"""

input_filename = 'currency.txt' #Input File Program Uses
output_filename = 'output_conversion.txt' #Output File program uses
conversion_num = []

def currency():
    input_file = open(input_filename,"r") 
    line_read = input_file.readlines() #Opens up file and reads all lines
    
    for i in line_read:
        j = i.split() # split each line up and add the number column to a list
        
        if j:
            conversion_num.append(j[1]) #appends content to list
            num = [float(x) for x in conversion_num] # str list to int list for calculations

    return num
    
def conversion_result(final):
    with open(output_filename, "a") as file:
        file.write(f"You now have: {final}\n") #Writes all outputs in the output file
   
def conversion():
    stop = True
    print("Welcome to the Foreign Exchange Market") #Output to display the currency store
    try:
        total = int(input("Please Enter Total Amount of CAD money you want to exchange: "))
    except ValueError:
        print("Sorry You need to have a numeric value") #Raises Exception if user enters invalid number
    
    if total <= 0:
        print("Sorry, the number has to be bigger than 0")
    
    while stop == True: # while loop to keep on asking user for different conversions of their money
        
        currency_picker = input("Please Enter the Code of Currency you want to exchange your CAD to, you can pick from USD , EUR, GBP, JPY, INR, AUD, when finished type Exit: ")
        
        if currency_picker == "Exit": #Stops while loop if user types Exit
            stop = False
            print("Thank you for using the Foreign Exchange Market,check how much you have in different currency in the output file. Have a great day!")
            
        else:
            try:
                value = int(input("Please Enter the Amount of Money you want to Exchange: "))
        
            except ValueError:
                print("Please enter a numeric value") #Raises Exception if user enters invalid number
            
                continue
            if value <= 0: #Spots if user enters a negative number
                print("Sorry, Only Numbers bigger than 0 can work")
                break
            
            total = total - value #Keeps track of how much money User has still left
            print("You have",total,"$ left") #Tells user how much money they still have left
            if total < 0: #Ends program if user exceeds total limit
                print("You can't exchange money anymore as your total has reached 0. Thank you for using the Foreign Exchange Market,check how much you have in different currency in the output file. Have a great day! ")
                break
            num = currency() #calls variable from diffent function currency()
        
            if currency_picker == "USD":
                final = round(num[0] * value,2) #Uses list iteration to find 1st element and multiplies user input of value 
                final = str(final) #changes int to str 
                conversion_result(final + "US$") #writes final answer on output file 
            
            elif currency_picker == "EUR": #Uses list iteration to find 2nd element and multiplies user input of value 
                final = round(num[1] * value,2)
                final = str(final)
                conversion_result(final + "€") #writes final answer on output file 
            
            elif currency_picker == "GBP":#Uses list iteration to find 3rd element and multiplies user input of value 
                final = round(num[2] * value,2)
                final = str(final)
                conversion_result(final + "£") #writes final answer on output file 
            
            elif currency_picker == "JPY":#Uses list iteration to find 4th element and multiplies user input of value 
                final = round(num[3] * value,2)
                final = str(final)
                conversion_result(final + "¥") #writes final answer on output file 
            
            elif currency_picker == "INR":#Uses list iteration to find 5th element and multiplies user input of value 
                final = round(num[4] * value,2)
                final = str(final)
                conversion_result(final + " Rupees") #writes final answer on output file 
            
            elif currency_picker == "AUD":#Uses list iteration to find 6th element and multiplies user input of value 
                final = round(num[5] * value,2)
                final = str(final)
                conversion_result(final + " AU$") #writes final answer on output file 
            
            else:
                print("Not applicable to convert") #IF user uses different currency from the 6 options, prints out this statement to tell user to do it again
    
    
if __name__ == "__main__":
    conversion() #Calls main function to start the program
    
