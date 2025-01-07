#Name of Program: Hangman Game
#Date of Completion: January 20, 2022
#Programmer(s) Name(s): Sadit Joarder, Rishi Mahajan, and Visahan Ravindran
#Description: Welcome to Hangman! the game entirely based on guessing skills. 
#This program is a basic hangman game, having pre-dtermined words for the user to guess. 
#If they desire, they can  add categories into the provided text files. 
#They will have a maximum of 6 strikes before the game is over, after 3 strikes, 
#they will be given a hint to help them guess to word. We hope you enjoy the game! Happy Guessing!!!

import tkinter
import random

#Restart Function 
def restart_function ():
  global restart

  #Destroys the canvas and window a new window can be made
  canvas.destroy ()
  window.destroy ()
  restart = True #Restart is set to true so the program loops again

#Function which keeps track of strikes and create the hangman
def strikes_left ():
  global strikes, restart
  
  #Lowers strike by one as everytime this function runs
  #it means they guessed a wrong letter
  strikes -= 1 
  
  #The if statements to check which part of the hangman to draw
  #and what other operations to run
  if (strikes == 5) :
    stickman_head = canvas.create_oval (330,170,360,190, width = 2)

  elif (strikes == 4) :
    stickman_body = canvas.create_line(347,190,347,230,width = 2)

  elif (strikes == 3) :

    #On the third strike gives the user a hint based on which category it's in
    hint_label.configure(text = ("Hint:", category_hint))
    stickman_left_hand = canvas.create_line(347,195,320,215,width = 2)

  elif (strikes == 2) :
    stickman_right_hand = canvas.create_line(347,195,374, 215, width = 2)

  elif (strikes == 1) :
    stickman_left_leg = canvas.create_line(347,230,320,250, width = 2)

  else:
    stickman_right_leg = canvas.create_line (347,230,374,250, width = 2)
    validation_label.configure (text = ("You lost, the word was", chosen_word) )
    restart_button = tkinter.Button (text = "Restart Game", command = restart_function)
    canvas.create_window (425,50, window = restart_button)
    
  strike_label.configure (text = ("Strikes Left:", strikes) )

#Show the letter on the GUI 
def reveal_letter (user_letter_two) : 
  global letter_list, final_word
  index_list = []
  final_word = ""
  
  for str_index in range (len (chosen_word) ): # Index of each letter in a string
    if (chosen_word [str_index].upper () ) == (user_letter_two.upper () ) : # Checks the matching letter's index
      index_list.append (str_index) # Appends the index, to figure out the positioning of the correct letter
  
  for index in index_list : # Replaces the underlines with the matching position  
    letter_list [index] = chosen_word [index] 

  for letter in letter_list : # Create the variable that is displayed on the GUI
    final_word += letter

  word_underline.configure (text = final_word) 

  # If there are no underlines left, the player has won the Game
  # A congratulations message will be displayed as well as a restart button 
  if (' _') not in (letter_list) :
    validation_label.configure (text = "You won!")
    restart_button = tkinter.Button (text = "Restart Game", command = restart_function)
    canvas.create_window (425, 50, window = restart_button)

# Function made for checking if the guess is right or not - Sadit
def guess_check (user_letter): 

  global guessed_letter_list
  correct_guess = False # Correct guess is set to false at the beginning 
  
  for letter in (chosen_word):
    # Checks if the letter is in the chosen word
    # To make sure that the lowercase does not matter
    if (letter.lower () == user_letter.lower () ): 
      reveal_letter (user_letter)
      correct_guess = True

  # If the guess does not match any of the words in the chosen word, it is in correct
  # User will be given 1 strike
  if ( correct_guess == False ) :
    strikes_left ()
  
#Function for checking if the guess is valid - Sadit
def valid_selections(): 
  global guessed_letter_list 

  # Takes the user guess as input
  user_guess = guess_input.get ()

  # Checks if the guess is in the alphabet and is one letter long
  if ( user_guess.isalpha() and len(user_guess) == 1 ) :
    validation_label.configure (text = "Valid Input")
    
    # If the guess has not been already made, it will add it to a guessed letters list
    if ( (user_guess + ",").lower() not in guessed_letter_list ) :
      guessed_letter_list.append ( (user_guess + ",").lower () )
      letters_stored_label.configure (text = ("Guessed Letters", guessed_letter_list) )
      guess_check (user_guess)
  # If it has already been enetered, it will then print out a message
    else:
      validation_label.configure (text = "Already entered letter")
    
  # If thhe guess is not valid, it will then print out a warning message
  else:
    validation_label.configure (text = "Invalid input, enter 1 letter in the alphabet")

#Graphics 
def graphics(): 
  #Globalization
  global canvas, window
  global guess_input
  global validation_label, word_underline, letters_stored_label, hint_label, strike_label
  global final_word
  global strikes

  # Window settings
  window = tkinter.Tk ()
  window.geometry ("500x600")
  window.title ("Hangman Game")
  canvas = tkinter.Canvas (window, bg = "#FFE5B4", height = 600, width = 500) 
  
  # Hangman stand is printed on the GUI using pack
  stand_base = canvas.create_line (350,400, 480,400,width = 4)
  stand_pole = canvas.create_line (410,150,410,400, width = 4)
  stand_pole_top = canvas.create_line (350,150,410,150, width = 4)
  stand_pole_end = canvas.create_line (350,150,350,170, width = 4)

  # Creating the buttons, entry fields, underlines, and labels
  # Using pack instead of grid
  guess_input = tkinter.Entry (window)
  canvas.create_window (120, 450, window = guess_input)

  submit_guess = tkinter.Button (text = "Submit Guess", command = valid_selections, font = "Arial 12")
  canvas.create_window (120,500, window = submit_guess)  

  hint_label = tkinter.Label (text = "Hint", font = "Arial 20",  bg = "#FFE5B4")
  canvas.create_window (100,50, window = hint_label)
  
  validation_label = tkinter.Label (text = "", font = "Arial 12",wraplength = 200,  bg = "#FFE5B4")
  canvas.create_window (350, 450, window = validation_label)

  letters_stored_label = tkinter.Label (text = (("Guessed Letters", guessed_letter_list)),font = "Arial 10 ", bg = "#FFE5B4", wraplength = 250)
  canvas.create_window (350, 500, window = letters_stored_label)

  word_underline = tkinter.Label (text = final_word, font = "Arial 20", bg = "#FFE5B4")
  canvas.create_window (175,270, window = word_underline)

  strike_label = tkinter.Label(text = ("Strikes Left:", strikes) , font = "Arial 10", bg = "#FFE5B4")
  canvas.create_window (375,550, window = strike_label)    
  
  canvas.pack ()
  window.mainloop ()

#Main Function
def main ():
  #Globalization of variables used outside of the function
  global chosen_word, wordbank_list, category_hint
  global strikes, restart
  global letter_list
  global guessed_letter_list
  global final_word

  restart = True #Restart set to true as the game has not ended yet
  file_in_name_two = "Rules.txt"

  rules_file = open (file_in_name_two, "r")
  rules_line = rules_file.readline ()

  while rules_line != "": 
        print (rules_line)
        rules_line = rules_file.readline () # reads through each line
  
  program_start = input ("Press enter to continue")

  while restart:
    restart = False
    wordbank_list = [] #Setting all list empty before the game starts
    letter_list = []
    final_word = "" 
    guessed_letter_list = []
    strikes = 6 # Number of strikes set to 6


    file_in_name = "Wordbank.txt" # File containing all the words
    input_file = open (file_in_name, "r")

    line_read = input_file.readline () 

    while line_read != "": 
        line_read = line_read.split () # Seperates each word in the line 
        wordbank_list.append (line_read) # Appends each word into the list
        
        length_line = len(line_read) # Length of each line
        line_read = input_file.readline () # reads through each line

    input_file.close()
    
    picked_category = random.randrange (0,len (wordbank_list) ) # Selects a category by utlizing category
    category_hint = wordbank_list [picked_category][0] # Select the first word in the line as the category name
    picked_word = random.randrange (1,len (wordbank_list[picked_category] ) )# Selects a word from the chosen category

    chosen_word = wordbank_list [picked_category] [picked_word] # Puts the chosen word into the variable instead of the index

    for i in (chosen_word) : 
      letter_list.append (" _") # For each letter in that word, it will be given a corresponding underline
      final_word = final_word + " _" 
    
      
    graphics () # Calls on the graphics function

#################

main ()
