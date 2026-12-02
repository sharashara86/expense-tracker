import sqlite3
conn = sqlite3.connect('expenses.db')
cursor = conn.cursor()
cursor.execute("""CREATE TABLE if not exists expenses(id integer primary key autoincrement,
name varchar(10),
amount float)""")
conn.commit()
expenses = []
def add_expense():
    name = input('Enter expense name: ')
    amount = float(input('Enter expense amount: '))
    cursor.execute(
         "insert into expenses(name, amount) values(?,?)",(name, amount)
    )
    conn.commit()
    print('Added!')
def view_expenses() :
       cursor.execute("select*from expenses")
       rows=cursor.fetchall()
       if not rows:
            print('No expenses found.')     
       for r in rows:
        print(r[1],"-",r[2])

def show_total():
     cursor.execute("select sum(amount) from expenses")
     total=cursor.fetchone()[0]
     print("total :",total or 0)
def delete_expenses():
     i=int(input("Enter the id to delete:"))
     cursor.execute("delete from expenses where id=?", (i,))
     conn.commit()
     print("Deleted!")   

while True:
      choice=input('1. Add 2.view 3.Total 4.Delete 5.Exit')
      if choice == '1':
            add_expense()
      elif choice == '2':
            view_expenses()
      elif choice == '3':
            show_total()
      elif choice == '4':
            delete_expenses()
      elif choice == '5':
            break
      else:
            print('Invalid choice.')