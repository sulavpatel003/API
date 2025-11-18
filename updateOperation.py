
import sqlite3

def update_approve_user(userId):
    print("first")
    try:
        conn = sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()
        print("second")

        cursor.execute("SELECT isApproved FROM User WHERE user_id = ?", (userId,))
        result = cursor.fetchone()
        print("third")

        if not result:
            conn.close()
            return "not_found"

        print("fourth")
        if result[0] == 1:
            conn.close()
            return "already_approved"

        print("fifth")
        cursor.execute("UPDATE User SET isApproved = 1 WHERE user_id = ?", (userId,))
        conn.commit()
        conn.close()
        return "approved"

    except Exception as e:
        print("error")
        print(f"An error occurred: {e}")
        return "error"

def updateproductdetails(productId,**formdata):
    try:
        conn = sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()

        set_clause = ', '.join(f"{key} = ?" for key in formdata.keys())
        values = tuple(formdata.values()) + (productId,)


        query = f'''
            UPDATE Products
            SET {set_clause}
            WHERE product_id = ?
        '''
        cursor.execute(query, values)



        conn.commit()



    except Exception as e:
       return "An error occurred: {e}"


def updateorderdetails(orderId,**formdata):
    try:
        conn = sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()

        set_clause = ', '.join(f"{key} = ?" for key in formdata.keys())
        values = tuple(formdata.values()) + (orderId,)


        query = f'''
            UPDATE Order_Details
            SET {set_clause}
            WHERE order_id = ?
        '''
        cursor.execute(query, values)



        conn.commit()



    except Exception as e:
       return "An error occurred: {e}"



def updatesellorderdetails(sellId,**formdata):
    try:
        conn = sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()

        set_clause = ', '.join(f"{key} = ?" for key in formdata.keys())
        values = tuple(formdata.values()) + (sellId,)


        query = f'''
            UPDATE Sell_History
            SET {set_clause}
            WHERE sell_id = ?
        '''
        cursor.execute(query, values)



        conn.commit()



    except Exception as e:
       return "An error occurred: {e}"


def updateavilablestock(productId,**formdata):
    try:
        conn = sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()

        set_clause = ', '.join(f"{key} = ?" for key in formdata.keys())
        values = tuple(formdata.values()) + (productId,)


        query = f'''
            UPDATE Available_Stock
            SET {set_clause}
            WHERE product_id = ?
        '''
        cursor.execute(query, values)



        conn.commit()



    except Exception as e:
       return "An error occurred: {e}"




def updateuserSirLogic(user_id, update_fields):
    try:
        if not update_fields:
            return "No fields to update"

        conn = sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()

        set_clause = ', '.join(f"{key} = ?" for key in update_fields.keys())
        values = tuple(update_fields.values()) + (user_id,)

        query = f"UPDATE User SET {set_clause} WHERE user_id = ?"
        cursor.execute(query, values)
        conn.commit()

        if cursor.rowcount == 0:
            conn.close()
            return "User not found or no changes applied"

        conn.close()
        return "User details updated successfully"

    except Exception as e:
        return f"An error occurred: {e}"






def updateproductSirLogic(product_id,updateProduct):
    try:
        conn = sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()

        for key, value in updateProduct.items():
           if key=="product_name":
               cursor.execute("UPDATE Products SET product_name = ? WHERE product_id = ?", (value, product_id))
           elif key=="product_price":
                cursor.execute("UPDATE Products SET product_price = ? WHERE product_id = ?", (value, product_id))
           elif key=="product_quantity":
                cursor.execute("UPDATE Products SET product_quantity = ? WHERE product_id = ?", (value, product_id))
           elif key=="product_category":
                cursor.execute("UPDATE Products SET product_category = ? WHERE product_id = ?", (value, product_id))
        conn.commit()
        return "Product details updated successfully"
    except Exception as e:
        return f"An error occurred: {e}"


def updateorderSirLogic(order_id,updateOrder):
    try:
        print("first")
        conn = sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()
        print("second")



        # 1️⃣ Fetch user_id from the order
        cursor.execute("SELECT user_id FROM Order_Details WHERE order_id = ?", (order_id,))
        user = cursor.fetchone()
        print("third")

        if not user:
            conn.close()
            return "Order not found"
        print("fourth")

        user_id = user[0]  
        print(f"fifth - user_id = {user_id}")

        cursor.execute("SELECT * FROM User WHERE user_id = ?", (user_id,))
        user_data = cursor.fetchone()
        print("sixth")

        if not user_data:
            conn.close()
            return "User not found"
        print("seventh")

        user_name = user_data[6]
        print(f"eighth - user_name = {user_name}")

        cursor.execute("UPDATE Order_Details SET user_name = ? WHERE order_id = ?", (user_name, order_id))
        print("ninth")


        for key, value in updateOrder.items():
           print("tenth")

           if key=="product_id":
               cursor.execute("UPDATE Order_Details SET product_id = ? WHERE order_id = ?", (value, order_id))

           elif key=="user_id":
                cursor.execute("UPDATE Order_Details SET user_id = ? WHERE order_id = ?", (value, order_id))
           elif key=="order_quantity":
                cursor.execute("UPDATE Order_Details SET order_quantity = ? WHERE order_id = ?", (value, order_id))
           elif key=="date_of_order_creation":
                cursor.execute("UPDATE Order_Details SET date_of_order_creation = ? WHERE order_id = ?", (value, order_id))
           elif key=="ordered_product_name":
                cursor.execute("UPDATE Order_Details SET ordered_product_name = ? WHERE order_id = ?", (value, order_id))
           elif key=="order_price":
                cursor.execute("UPDATE Order_Details SET order_price = ? WHERE order_id = ?", (value, order_id))
           elif key=="order_status":
                cursor.execute("UPDATE Order_Details SET order_status = ? WHERE order_id = ?", (value, order_id))
           elif key=="category":
                cursor.execute("UPDATE Order_Details SET category = ? WHERE order_id = ?", (value, order_id))
           elif key=="message":
                cursor.execute("UPDATE Order_Details SET message = ? WHERE order_id = ?", (value, order_id))
           elif key == "isApproved":
                cursor.execute("UPDATE Order_Details SET isApproved = ? WHERE order_id = ?", (value, order_id))
        conn.commit()
        return "Order details updated successfully"
    except Exception as e:
        return f"An error occurred: {e}"






def updatesellSirLogic(sell_id,updateSell):
    try:
        conn= sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()

        for key, value in updateSell.items():
            if key=="product_id":
                cursor.execute("UPDATE Sell_History SET product_id = ? WHERE sell_id = ?", (value, sell_id))
            elif key=="quantity":
                cursor.execute("UPDATE Sell_History SET quantity = ? WHERE sell_id = ?", (value, sell_id))
            elif key=="total_amount":
                cursor.execute("UPDATE Sell_History SET total_amount = ? WHERE sell_id = ?", (value, sell_id))
            elif key=="date_of_sell":
                cursor.execute("UPDATE Sell_History SET date_of_sell = ? WHERE sell_id = ?", (value, sell_id))
            elif key=="product_name":
                cursor.execute("UPDATE Sell_History SET product_name = ? WHERE sell_id = ?", (value, sell_id))
            elif key=="price":
                cursor.execute("UPDATE Sell_History SET price = ? WHERE sell_id = ?", (value, sell_id))
            elif key=="user_name":
                cursor.execute("UPDATE Sell_History SET user_name = ? WHERE sell_id = ?", (value, sell_id))
            elif key=="user_id":
                cursor.execute("UPDATE Sell_History SET user_id = ? WHERE sell_id = ?", (value, sell_id))
            elif key=="remaining_stock":
                cursor.execute("UPDATE Sell_History SET remaining_stock = ? WHERE sell_id = ?", (value, sell_id))
        conn.commit()
        return "Sell details updated successfully"
    except Exception as e:
        return f"An error occurred: {e}"




def updateavilablestockSirLogic(product_id,updateAvailableStock):
    try:
        conn = sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()

        for key, value in updateAvailableStock.items():
           if key=="product_name":
               cursor.execute("UPDATE Available_Stock SET product_name = ? WHERE product_id = ?", (value, product_id))
           elif key=="product_quantity":
                cursor.execute("UPDATE Available_Stock SET product_quantity = ? WHERE product_id = ?", (value, product_id))
           elif key=="product_price":
                cursor.execute("UPDATE Available_Stock SET product_price = ? WHERE product_id = ?", (value, product_id))
           elif key=="product_category":
                cursor.execute("UPDATE Available_Stock SET product_category = ? WHERE product_id = ?", (value, product_id))
           elif key=="user_id":
                cursor.execute("UPDATE Available_Stock SET user_id = ? WHERE product_id = ?", (value, product_id))
           elif key=="user_name":
                cursor.execute("UPDATE Available_Stock SET user_name = ? WHERE product_id = ?", (value, product_id))

        conn.commit()
        return "Available stock details updated successfully"
    except Exception as e:
        return f"An error occurred: {e}"

