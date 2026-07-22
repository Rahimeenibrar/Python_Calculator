while True:
          try:
             num1=int(input("enter first number here : "))
             num2=int(input("enter second number here : "))
             operation=input("Enter operand you want to perform operation on number + ,- ,*, / , % : ")

          except ValueError:
              print("Please enter a valid number not a character")
              continue


          if operation=='+':
               print( f"the sum of {num1} and {num2} is : {num1+num2}")

          elif operation=='-':
               print(f"THE subtraction of {num1} and {num2} is : {num1-num2}")

          elif operation=='*':
               print(f"The multiplication of {num1} and {num2} is : {num1*num2}")

          elif operation=='/':
                 if num2==0:
                    print("Cannot be divided by the zero!!")

                 else:
                    print(f"The division of {num1} by {num2} is : {num1/num2}")

          elif operation=='%':
                 if num2==0:
                    print("Cannot perform modulus by zero.Input any other number.")
                 else:
                     print(f"The mode of {num1} by {num2} is : {num1%num2}")

          else:
                      print("Enter a valid operator")
          choice = input("Do you want to perform another operation ? (y/n):")
          if choice.lower()=='n':
              print("Thank you for using the Calculator!")
              break