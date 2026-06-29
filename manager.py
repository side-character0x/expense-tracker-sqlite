from services import Services

class Manager:
    def __init__(self,conn):
        self.services=Services(conn)
        self.conn=conn
        self.cursor=self.conn.cursor()
    def menu(self,user):
        while True:
            choice=input("MENU:\n1.Add expense\n2.Delete account\n3.View users\n4.View expenses\n5.Exit\nEnter your choice:")
            if choice=="1":
                while True:
                    try:
                        expense=int(input("Enter the amount of expense:"))
                        category=input("Enter the category of the expense:")
                        if expense<=0:
                            print("Invalid amount! Amount should be positive.")
                        else:
                            self.services.add_expense(user,expense,category)
                            print("Expense added.")
                            break
                    except ValueError:
                        print("Invalid amount! Please try again.")
            elif choice=="2":
                while True:
                    choice=input("Delete this account?(y/n)").lower()
                    if choice=="y":
                        self.services.delete_acc(user)
                        print("Account Deleted.\nExiting...")
                        return
                    elif choice=="n":
                        pass
                    else:
                        print("Invalid option. Please enter 'y' or 'n'")
            elif choice=="3":
                users=self.services.view_users()
                print(f"{'ID':<6}NAME")
                print("-"*26)
                for id,name in users:
                    print(f"{id:<6}{name}")
            elif choice=="4":
                data=self.services.view_expenses(user)
                print(f"Expense report of userid {user}")
                print("="*22)
                print(f"{'Expense':<10}{'category'}")
                for expense, category in data:
                    print(f"{expense:<10}{category}")
            elif choice=="5":
                print("Exiting....")
                return
            else:
                print("Invalid choice! Please enter a valid option.")