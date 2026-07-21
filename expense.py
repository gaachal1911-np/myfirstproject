
def add_expense(expenses):
    name=input("Enter expense name:")
    amount=float(input("Enter amount:"))
    expenses.append({"name":name,"amount":amount})
    print("\nExpense added successfully!")

def view_expenses(expenses):
    if not expenses:
     print("\n No expenses recorded yet.")
     return

    print("\n"+"="*35)
    print("      EXPENSE LIST")
    print("="*35)

    for i,expense in enumerate(expenses,start=1):
      print(f"{i}.{expense['name']:<20} ₹{expense['amount']:.2f}")

    print("="*35)

def total_expenses(expenses):
    total=sum(expense["amount"] for expense in expenses)
    print(f"\nTotal Expenses:₹{total:.2f}")
          
def main():
    expenses=[]

    while True:
      print("\n"+"="*35)
      print("    PERSONAL EXPENSE TRACKER")
      print("="*35)
      print("1.Add Expense")
      print("2.View Expense")
      print("3.Show Total Expenses")
      print("4.Exit")
      print("="*35)

      choice=input("Enter your choice:")

      if choice=="1":
        add_expense(expenses)

      elif choice=="2":
        view_expenses(expenses)

      elif choice=="3":
        total_expenses(expenses)
    
      elif choice=="4":
        print("\nThank  you for using Expense Tracker!")
        break
      
      else:
        print("\nInvalid choice.Please try again.")

if __name__=="__main__":
  main()