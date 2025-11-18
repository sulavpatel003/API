import sqlite3


def get_all_users():
    conn=sqlite3.connect("my_medicalshop.db")
    cursor=conn.cursor()

    cursor.execute(
        '''
        SELECT * FROM User
        '''
    )

    users=cursor.fetchall()

    userJson=[]
    for user in users:
        tempuser={

            "id": user[0],
            "user_id": user[1],
            "user_password": user[2],
            "date_of_account_created": user[3],
            "isApproved": user[4],
            "isBlocked": user[5],
            "name": user[6],
            "address": user[7],
            "email": user[8],
            "phone_number": user[9],
            "pin_code": user[10],
        }
        userJson.append(tempuser)

    
    conn.close()
    print(userJson)

    return userJson




def getspecificuser(userId):
    conn=sqlite3.connect("my_medicalshop.db")
    cursor=conn.cursor()


    cursor.execute('''
         SELECT * FROM User WHERE user_id=?
        ''', (userId,))

    user=cursor.fetchone()
    tempuser={

            "id": user[0],
            "user_id": user[1],
            "user_password": user[2],
            "date_of_account_created": user[3],
            "isApproved": user[4],
            "isBlocked": user[5],
            "name": user[6],
            "address": user[7],
            "email": user[8],
            "phone_number": user[9],
            "pin_code": user[10],
        }
    return tempuser
    cursor.close()
  


def get_all_products():
    conn=sqlite3.connect("my_medicalshop.db")
    cursor=conn.cursor()

    cursor.execute(
        '''
        SELECT * FROM Products
        '''
    )

    products=cursor.fetchall()

    productJson=[]
    for product in products:
        tempproduct={

            "id": product[0],
            "product_id": product[1],
            "product_name": product[2],
            "product_price": product[3],
            "product_category": product[4],
            "product_quantity": product[5],
            
        }
        productJson.append(tempproduct)
    
    conn.close()
    print(productJson)

    return productJson





def getspecificproductfromdb(productId):
    conn=sqlite3.connect("my_medicalshop.db")
    cursor=conn.cursor()


    cursor.execute('''
         SELECT * FROM Products WHERE product_id=?
        ''', (productId,))


    product=cursor.fetchone()
    tempproduct={

            "id": product[0],
            "product_id": product[1],
            "product_name": product[2],
            "product_price": product[3],
            "product_category": product[4],
            "product_quantity": product[5],
          
        }
    

    cursor.close()
    conn.close()
    return tempproduct
    



def get_all_orders():
    conn=sqlite3.connect("my_medicalshop.db")
    cursor=conn.cursor()

    cursor.execute(
        '''
        SELECT * FROM Order_Details
        '''
    )

    orders=cursor.fetchall()

    orderJson=[]
    for order in orders:
        temporder={

            "id": order[0],
            "order_id": order[1],
            "user_id": order[2],
            "product_id": order[3],
            "isApproved": order[4],
            "order_quantity": order[5],
            "date_of_order_creation": order[6],
            "order_price": order[7],
            "total_amount" : order[8],
            "orderd_product_name": order[9],
            "user_name": order[10],
            "messaage": order[11],
            "category": order[12],
        }
        orderJson.append(temporder)

    
    conn.close()
    print(orderJson)

    return orderJson



def getspecificorder(orderId):
    conn=sqlite3.connect("my_medicalshop.db")
    cursor=conn.cursor()


    cursor.execute('''
         SELECT * FROM Order_Details WHERE order_id=?
        ''', (orderId,))
    



    order=cursor.fetchone()
    temporder={

            "id": order[0],
            "order_id": order[1],
            "user_id": order[2],
            "product_id": order[3],
            "isApproved": order[4],
            "order_quantity": order[5],
            "date_of_order_creation": order[6],
            "order_price": order[7],
            "total_amount" : order[8],
            "orderd_product_name": order[9],
            "user_name": order[10],
            "messaage": order[11],
            "category": order[12],
        }
    return temporder
    cursor.close()




def get_all_sells():
    conn=sqlite3.connect("my_medicalshop.db")
    cursor=conn.cursor()

    cursor.execute(
        '''
        SELECT * FROM Sell_History

        '''
    )

    sells=cursor.fetchall()

    sellJson=[]
    for sell in sells:
        tempsell={

            "id": sell[0],
            "sell_id": sell[1],
            "product_id": sell[2],
            "quantity": sell[3],
            "remaining_stock": sell[4],
            "date_of_sell": sell[5],
            "total_amount": sell[6],
            "price": sell[7],
            "product_name": sell[8],
            "user_name": sell[9],
            "user_id": sell[10],
        }
        sellJson.append(tempsell)


    
    conn.close()
    print(sellJson)

    return sellJson



def getspecificsell(sellId):
    conn=sqlite3.connect("my_medicalshop.db")
    cursor=conn.cursor()


    cursor.execute('''
         SELECT * FROM Sell_History WHERE sell_id=?
        ''', (sellId,))
    


    sell=cursor.fetchone()
    
    tempsell={

            "id": sell[0],
            "sell_id": sell[1],
            "product_id": sell[2],
            "quantity": sell[3],
            "remaining_stock": sell[4],
            "date_of_sell": sell[5],
            "total_amount": sell[6],
            "price": sell[7],
            "product_name": sell[8],
            "user_name": sell[9],
            "user_id": sell[10],
        }
    cursor.close()
    return tempsell
    




def get_all_avilable_stock():
    conn=sqlite3.connect("my_medicalshop.db")
    cursor=conn.cursor()


    cursor.execute(
        '''
        SELECT * FROM Available_Stock
        '''
    )
    avilablestock=cursor.fetchall()
    avilablestockJson=[]
    for avilablestock in avilablestock:
        tempavilablestock={

            "id": avilablestock[0],
            "product_id": avilablestock[1],
            "product_name": avilablestock[2],
            "product_price": avilablestock[3],
            "product_category": avilablestock[4],
            "product_quantity": avilablestock[5],
            "user_id": avilablestock[6],
            "user_name": avilablestock[7],
        
            
        }
        avilablestockJson.append(tempavilablestock)

    conn.close()
    print(avilablestockJson)

    return avilablestockJson



def getspecificavilablestock(productId):
    conn=sqlite3.connect("my_medicalshop.db")
    cursor=conn.cursor()


    cursor.execute('''
         SELECT * FROM Available_Stock WHERE product_id=?
        ''', (productId,))
    



    avilablestock=cursor.fetchone()
    tempavilablestock={

            "id": avilablestock[0],
            "product_id": avilablestock[1],
            "product_name": avilablestock[2],
            "product_price": avilablestock[3],
            "product_category": avilablestock[4],
            "product_quantity": avilablestock[5],
            "user_id": avilablestock[6],
            "user_name": avilablestock[7],
        
            
        }
    
    conn.close()
    print(tempavilablestock)
    return tempavilablestock
   
  


    
