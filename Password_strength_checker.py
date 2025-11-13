#let me use regular experssions (paterns for finding text)
import re 

#a function that checks how strong a password is
def check_password_strength(password):

    # ask chat what this does 
    strength = 0 

    # will a message on how weak or stronge your password is later in this variable
    remark = ""

    #check the password length
    # if password has 8 or more charcters, it get 1 point
    if len(password) >= 8: 
        strength += 1

    # if password is atleast 12 charcters long, it gets another point 
    if len(password) >= 12: 
        strength += 1

    #check to see if password contain any lowecase letter to add another point 
    if re.search(r"[a-z]", password):
        strength += 1

    # check to see if password have any numbers to add another point
    if re.search(r"[0-9]", password): 
        strength += 1

    # check to see if password have any speical chatcter to give it another extra point 
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1 

    #Give user feedback on their password

    #if totoal socre is two or less, the password is weak
    if strength <= 2: 
        remark = "Weak password, you're going to get hack"

    # check ti se if password is between 3 & 4, if it is than it a moderate password
    elif 3 <= strength <= 4: 
        remark = "Moderate password, you can do beter than that "
    
    # if the score is 5 or higher, the password is strong
    else: 
        remark = "Strong Password"

    #print out result
    print(f"\nPassword: {password}")  # Show the password entered
    print(f"Strength Score: {strength}/6")  # Show total score out of 6
    print(f"Result: {remark}")  # Display the feedback message


#Ask user to enter a password
password = input("Enter your password to check: ")

# Call the function and pass the password
check_password_strength(password)
