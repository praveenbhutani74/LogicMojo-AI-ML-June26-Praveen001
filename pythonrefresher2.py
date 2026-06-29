# - **Exercise 1:**
#   - Given the list my_list = [10, 20, 30, 40, 50, 60, 70], write a slicing operation to extract the elements from index 2 to 5.
#   - Expected Output: [30, 40, 50]

# - **Exercise 2:**
#   - How would you reverse the list my_list using slicing?
#   - Expected Code: my_list[::-1]

# - **Exercise 3:**
#   - What will be the output of my_list[1:6:3] for the list my_list = [1, 2, 3, 4, 5, 6, 7, 8]?
#   - Expected Output: [2, 5]

my_list = [10, 20, 30, 40, 50, 60, 70]
sliced_list= my_list[2:5]
print(sliced_list)


reverse_list= my_list[::-1]
print(reverse_list)

startstoplist=my_list[1:6:3]
print(startstoplist)


'''
Question 1 -
1. Take an integer as input from the user.
2. Calculate cube of the input.
3. If result > 50 print "Massive Number" else print "Small Number".
4. After this, print "EXECUTION COMPLETE!"
'''

user_input= int(input("Enter Input Number:"))

cubeValue= user_input**3

if(cubeValue>50):
    print("Massive Number")
else:
    print("Small Number")

print("EXECUTION COMPLETE!")




'''
Question 2 -
1. Take a password as input from User.
2. Take another input to verify password.
3. Print "Successfully Verified!" if both passwords are same.
4. Print "Verification Failed!" otherwise.
'''

userInput1 = input("Enter password")
userInput2 = input("Enter Confirm Password")

if(userInput1 == userInput2):
    print("Successfully Verified!")
else:
    print("Verification Failed!") 


    
