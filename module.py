import miniproject
while True:

    choice = int(input("Enter your choice (1-10): "))
    if choice == 1:
        a=int(input("enter the number:"))
        b=int(input("enter the number:"))
        print(miniproject.swap(a,b))
    elif choice == 2:
        a=input("enter the name:")
        print(miniproject.data(a))
    elif choice ==3:
        a=input("enter the name:")
        print(miniproject.counts(a))
    elif choice ==4:
        n=input("enter the details:")
        print(miniproject.sort(a))
    elif choice ==5:
        name=input("enter the name:")
        print(miniproject.palindrome(name))
    elif choice ==6:
        n=int(input("enter the number:"))
        print(miniproject.fact(n))
    elif choice ==7:
        age=int(input("enter the age:"))
        print(miniproject.vote(age))
    elif choice ==8:
        a=int(input("enter the number:"))
        b=int(input("enter the number:"))
        print(miniproject.GCD(a,b))
    elif choice ==9:
        n=input("enter the numbder:")
        print(miniproject.reverse(n))
        
    elif choice==10:
        print("Thank you")
        break
    else:
        print("invalid choice")
