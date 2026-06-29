
class Services:
    def __init__(self,conn):
        self.conn=conn
        self.cursor=self.conn.cursor()
    def add_user(self,name):
        self.cursor.execute("INSERT INTO users(user_name) VALUES(?)",(name,))
    def add_expense(self,uid,amt,category):
        self.cursor.execute("INSERT INTO expense(user_id,amount,category) VALUES(?,?,?)",(uid,amt,category))
        self.conn.commit()
    def delete_acc(self,uid):
        self.cursor.execute("DELETE FROM users WHERE user_id=?",(uid,))
        self.conn.commit()
    def view_users(self):
        self.cursor.execute("SELECT * FROM users")
        users=self.cursor.fetchall()
        return users
    def view_expenses(self,uid):
        self.cursor.execute("SELECT amount, category FROM expense WHERE user_id=?",(uid,))
        data=self.cursor.fetchall()
        return data
        




