import sqlite3
import uuid
from datetime import date
from flask import jsonify,request


def createUser(name, password, phonenumber, email, pincode, address):


    try:
        conn = sqlite3.connect("my_medicalshop.db")

        cursor = conn.cursor()
        date_of_account_creation = date.today()
        uuid_id = str(uuid.uuid4())

        cursor.execute('''INSERT INTO User(user_id,password,date_of_account_creation,isApproved,isBlocked,name,address,email,phone_number,pincode) VALUES(?,?,?,?,?,?,?,?,?,?
                   )''',
                   (uuid_id,password, date_of_account_creation,0,0, name ,address,email,phonenumber,pincode))
        
        conn.commit()
        conn.close()
        
        return jsonify({"message": "User created successfully", "status": 200})
    except Exception as e:
        return "User creation failed"

def createProduct(
        product_name,
        product_price,
        product_category,
        product_quantity,        
):
    try:
        conn = sqlite3.connect("my_medicalshop.db")
        cursor = conn.cursor()
       
        uuid_id = str(uuid.uuid4())

        cursor.execute('''
INSERT INTO Products(product_id,product_name,product_price,product_category,product_quantity) VALUES(?,?,?,?,?)

''',(uuid_id,product_name,product_price,product_category,product_quantity))
        
        conn.commit()
        conn.close()
        
        return jsonify({"message": "Product created successfully", "status": 200})
    except Exception as e:
        return "Product creation failed"


def createOrder(
        user_id, product_id, isApproved, order_quantity, order_price, total_amount, ordered_product_name, user_name, message, category
):
    try:
        conn = sqlite3.connect("my_medicalshop.db")
        cursor = conn.cursor()

        date_of_order_creation = date.today()
        uuid_id = str(uuid.uuid4())

        cursor.execute(
            ''' 
            INSERT INTO Order_Details (
                order_id, user_id, product_id, isApproved, order_quantity, date_of_order_creation,
                order_price, total_amount, ordered_product_name, user_name, message, category
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''',
            (
                uuid_id, user_id, product_id, isApproved, order_quantity, date_of_order_creation,
                order_price, total_amount, ordered_product_name, user_name, message, category
            )
        )

        conn.commit()
        conn.close()

        return jsonify({"message": "Order created successfully", "status": 200})

    except Exception as e:
        return jsonify({"message": str(e), "status": 500})


def createsellorder(
        

        product_id,quantity,remaining_stock,total_amount,price,product_name,user_name,user_id
):
    

    try:

        conn = sqlite3.connect("my_medicalshop.db")

        cursor = conn.cursor()
        date_of_sell = date.today()
        uuid_id = str(uuid.uuid4())



        cursor.execute(
            '''
INSERT INTO Sell_History(
sell_id,product_id,quantity,remaining_stock,date_of_sell,total_amount,price,product_name,user_name,user_id)

VALUES(?,?,?,?,?,?,?,?,?,?)



''', (uuid_id,product_id,quantity,remaining_stock,date_of_sell,total_amount,price,product_name,user_name,user_id))

        conn.commit()
        conn.close()
        
        return jsonify({"message": "sell order  successfully", "status": 200})



    except Exception as e:
        return jsonify({"message": e, "status": 500})


def createAvailablestock(
        product_id,product_name,product_price,product_category,product_quantity,user_id,user_name
):
    try:
        conn = sqlite3.connect("my_medicalshop.db")

        cursor = conn.cursor()
    
        cursor.execute('''
    INSERT INTO Available_Stock(
                   product_id,product_name,product_price,product_category,product_quantity,user_id,user_name
                   
                   
                   )

                     VALUES(?,?,?,?,?,?,?)

''',(product_id,product_name,product_price,product_category,product_quantity,user_id,user_name))
        conn.commit()
        conn.close()
        
        return jsonify({"message": "Available stock created successfully", "status": 200})
    

    except Exception as e:
        return jsonify({"message": e, "status": 500})
    

    
