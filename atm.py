import mysql.connector as sql

conn = sql.connect(
    host="localhost",
    user="root",
    password="manager",
    database="ATM_MACHINE"
)
cur = conn.cursor()

def menu():
    print("\n1. Create Account")
    print("2. Login")
    print("3. Exit")

while True:
    menu()
    op = int(input("Enter choice: "))

    if op == 1:
        acc = int(input("Enter 4-digit account number: "))
        cur.execute("SELECT * FROM records WHERE ACCONT_NO=%s", (acc,))
        if cur.fetchone():
            print("Account already exists")
        else:
            name = input("Enter name: ")
            pwd = int(input("Enter password: "))
            cur.execute(
                "INSERT INTO records (ACCONT_NO,PASSWORD,NAME) VALUES (%s,%s,%s)",
                (acc, pwd, name)
            )
            conn.commit()
            print("Account created successfully")

    elif op == 2:
        acc = int(input("Enter account number: "))
        pwd = int(input("Enter password: "))

        cur.execute("SELECT PASSWORD FROM records WHERE ACCONT_NO=%s", (acc,))
        data = cur.fetchone()

        if data and data[0] == pwd:
            print("Login successful")
            while True:
                print("\n1.Deposit\n2.Withdraw\n3.Check Balance\n4.Exit")
                ch = int(input("Enter choice: "))

                if ch == 1:
                    amt = int(input("Amount: "))
                    cur.execute(
                        "UPDATE records SET BALANCE=BALANCE+%s WHERE ACCONT_NO=%s",
                        (amt, acc)
                    )
                    conn.commit()
                    print("Deposited")

                elif ch == 2:
                    amt = int(input("Amount: "))
                    cur.execute("SELECT BALANCE FROM records WHERE ACCONT_NO=%s", (acc,))
                    bal = cur.fetchone()[0]
                    if amt > bal:
                        print("Insufficient balance")
                    else:
                        cur.execute(
                            "UPDATE records SET BALANCE=BALANCE-%s WHERE ACCONT_NO=%s",
                            (amt, acc)
                        )
                        conn.commit()
                        print("Withdrawn")

                elif ch == 3:
                    cur.execute("SELECT BALANCE FROM records WHERE ACCONT_NO=%s", (acc,))
                    print("Balance:", cur.fetchone()[0])

                else:
                    break
        else:
            print("Invalid login")

    else:
        print("Exiting")
        break

cur.close()
conn.close()
