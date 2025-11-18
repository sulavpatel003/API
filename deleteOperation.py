import sqlite3
import uuid
from datetime import date
from flask import jsonify,request


def deleteUserById(user_id):
    try:
        conn = sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()

        cursor.execute("DELETE FROM User WHERE user_id = ?", (user_id,))
        conn.commit()

        if cursor.rowcount == 0:
            return "User not found"
        return "User deleted successfully"
    except Exception as e:
        return f"An error occurred: {e}"
    

def deleteProductById(product_id):
    try:
        conn = sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()

        cursor.execute("DELETE FROM Products WHERE product_id = ?", (product_id,))
        conn.commit()

        if cursor.rowcount == 0:
            return "Product not found"
        return "Product deleted successfully"
    except Exception as e:
        return f"An error occurred: {e}"
    

def deleteOrderById(order_id):
    try:
        conn = sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()

        cursor.execute("DELETE FROM Order_Details WHERE order_id = ?", (order_id,))
        conn.commit()

        if cursor.rowcount == 0:
            return "Order not found"
        return "Order deleted successfully"
    except Exception as e:
        return f"An error occurred: {e}"
    

def deleteSellHistoryById(sell_id):
    try:
        conn = sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()

        cursor.execute("DELETE FROM Sell_History WHERE sell_id = ?", (sell_id,))
        conn.commit()

        if cursor.rowcount == 0:
            return "Sell history record not found"
        return "Sell history record deleted successfully"
    except Exception as e:
        return f"An error occurred: {e}"
    


def deleteAvailableStockById(product_id):
    try:
        conn = sqlite3.connect('my_medicalshop.db')
        cursor = conn.cursor()

        cursor.execute("DELETE FROM Available_Stock WHERE product_id = ?", (product_id,))
        conn.commit()

        if cursor.rowcount == 0:
            return "Product not found in available stock"
        return "Available stock item deleted successfully"
    except Exception as e:
        return f"An error occurred: {e}"