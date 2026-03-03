from pyscript import display, document

def signme_up(e):

    # Clears previous output messages      
    document.getElementById("result").innerHTML = ""
    document.getElementById("output").innerHTML = ""
    
    
    tempfullname = document.getElementById("fullname").value.strip()
    fullname = tempfullname.title()
    username = document.getElementById("username").value.strip()
    password = document.getElementById("password").value.strip()


    # Check if fields are empty
    if fullname == "" or username == "" or password == "":
        document.getElementById("result").innerHTML = "Error: All fields are required."
        return
    
    if not tempfullname == fullname:
        document.getElementById("result").innerHTML = "Error: Full Name must use Proper Capitalization (Title Case)." #This checks proper capitalization
        document.getElementById("output").innerHTML = ""
        return
        #Some of these are just failsafe
        
    
    if len(username)<7:
        display("Error: Username must contain at least 7 characters.", target="result") #This checks if the username has 7 characters
        return
    
    if not any(y.isalpha() for y in password): # This checks if the password contains at least one letter
        document.getElementById("result").innerHTML = f"Password must contain at least one letter."
        return
    
    if not any(y.isdigit() for y in password): # This checks if the password contains at least one digit
         document.getElementById("result").innerHTML = f"Password must contain at least one digit."
         return
    
    if not any(y in "!@#$%^&*()-_=+[{]};:<.>/?`~" for y in password): # This checks if the password contains at least one special character
         document.getElementById("result").innerHTML = f"Password must contain at least one special character."
         return
    
    if len(password) < 10: # Check if the password is at least 10 characters long
         document.getElementById("result").innerHTML = f"Password must be at least 10 characters long."
         return
    
    if username and password: #If every requirement has been met
        display("Registration Successful!", target="result")
        document.getElementById("output").innerHTML = f"""
    <b>Name:</b> {fullname}<br>
    <b>Username:</b> {username}
    """