from interface import Startup
from manager import Manager
from database import Database

db=Database()
db.create_tables()

class Main:
    def __init__(self):
        conn=db.conn
        self.startup=Startup(conn)
        self.manager=Manager(conn)
    def home(self):
        while True:
            while True:
                choice=input("1.Sign up\n2.Log in\n3.Exit\nEnter your choice:")
                if choice=="1":
                    uid=self.startup.signin()
                    break
                elif choice=="2":
                    uid=self.startup.login()
                    break
                elif choice=="3":
                    print("Exiting...")
                    return
                else:
                    print("Invalid option. Please try again.")
            self.manager.menu(uid)
Main().home()
            