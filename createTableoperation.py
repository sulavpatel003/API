import sqlite3

def createtable():
    conn=sqlite3.connect("my_medicalshop.db")

    cursor=conn.cursor()


    cursor.execute('''CREATE TABLE IF NOT EXISTS User(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id VARCHAR(255) ,
        password VARCHAR(100) ,
        date_of_account_creation DATE ,
        isApproved BOOLEAN ,
        isBlocked BOOLEAN ,
        name VARCHAR(255) ,
        address VARCHAR(255),
        email VARCHAR(255) ,
        phone_number VARCHAR(255) ,
        pincode VARCHAR(255) 
       )
                   
    '''
                   
        )
    


    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Products(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id VARCHAR(255) ,
        product_name VARCHAR(255) ,
        product_price FLOAT ,
        product_category VARCHAR(255), 
        product_quantity INT 
    
       )
  

 ''')
       
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Order_Details(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id VARCHAR(255) ,
                    user_id VARCHAR(255) ,
                    product_id VARCHAR(255) ,
                    isApproved BOOLEAN ,
                    order_quantity INT ,
                    date_of_order_creation  DATE ,
                    order_price FLOAT ,
                     total_amount FLOAT ,
                   ordered_product_name VARCHAR(255) ,
                   user_name VARCHAR(255) ,
                   message VARCHAR(1000) ,
                   category VARCHAR(255) 
             
                   )

    ''')
    

    cursor.execute('''
     CREATE TABLE IF NOT EXISTS Sell_History(
                   
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    sell_id VARCHAR(255) ,
                    product_id VARCHAR(255) ,
                   quantity INT ,
                   remaining_stock INT ,
                     date_of_sell DATE ,
                     total_amount FLOAT ,
                   price FLOAT ,
                   product_name VARCHAR(255) ,
                     user_name VARCHAR(255) ,
                     user_id VARCHAR(255) 
                
                   )




''')
    




    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Available_Stock(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id VARCHAR(255) ,
        product_name VARCHAR(255) ,
        product_price FLOAT ,
        product_category VARCHAR(255), 
        product_quantity INT ,
                   user_id VARCHAR(255) ,
                     user_name VARCHAR(255) 
       
       )




''')

    conn.commit()
    conn.close()

