from services import Services

class Startup:
    def __init__(self,conn):
        self.services=Services(conn)
        self.conn=conn
        self.cursor=self.conn.cursor()
    def signin(self):
        while True:
            name=input("Enter the usename:")
            self.services.add_user(name)
            print(f"Logged in as {name}")
            self.conn.commit()
            self.cursor.execute("SELECT user_id FROM users WHERE user_name=?",(name,))
            uid=self.cursor.fetchone()[0]
            return uid
            # if not name.strip():
            #     print("Username should not be empty.")
            #     continue
            # self.cursor.execute("SELECT * FROM users WHERE user_name=?",(name,))
            # user=self.cursor.fetchone()
            # if user is None:
            #     self.services.add_user(name)
            #     print(f"Logged in as {name}")
            #     self.conn.commit()
            #     self.cursor.execute("SELECT user_id FROM users WHERE user_name=?",(name,))
            #     uid=self.cursor.fetchone()[0]
            #     return uid
            # else:
            #     print("User_name already exists.")
    def login(self):
        while True:
            name=input("Enter the username:")
            self.cursor.execute("SELECT * FROM users WHERE user_name=?",(name,))
            user=self.cursor.fetchall()
            if not user:
                print("User does not exist.")
            else:
                print(f"Logged in as {user[0][1]}")
                return user[0][0]
