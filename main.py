
from flask import Flask,jsonify,request,render_template
from createTableoperation import createtable
from addOperation import createUser,createAvailablestock,createOrder,createProduct,createsellorder
from authUser import authenticate_user
from reedoperation import get_all_users,getspecificuser,get_all_orders,get_all_avilable_stock,get_all_products,get_all_sells,getspecificavilablestock,getspecificproductfromdb,getspecificorder,getspecificsell
from updateOperation import update_approve_user,updateproductdetails,updateavilablestock,updateorderdetails,updatesellorderdetails,updateorderSirLogic,updateproductSirLogic,updatesellSirLogic,updateavilablestockSirLogic,updateuserSirLogic
from deleteOperation import deleteAvailableStockById,deleteOrderById,deleteProductById,deleteSellHistoryById,deleteUserById

app = Flask(__name__)



@app.route('/',methods=['GET'])
def hello1():

    return 'Hello from Flask!'


@app.route('/user',methods=['GET'])
def hello():
    return {"hello": "h1", "hello2": "h2"}



@app.route('/createuser',methods=['POST'])
def create_user():

    try:

        name = request.form['name']
        password = request.form['password']
        phonenumber = request.form['phonenumber']
        email = request.form['email']
        pincode = request.form['pincode']
        address = request.form['address']



        response= createUser(name=name,password=password,phonenumber=phonenumber,email=email,pincode=pincode,address=address)

        return response

    except Exception as e:
        return jsonify({"message": "User creation failed", "status": 500})


@app.route('/login',methods=['POST'])
def login_user():
    try:
        email = request.form['email']
        password = request.form['password']


        user=authenticate_user(email=email,password=password)


        if user:
            return jsonify({"message": user[1] , "status": 200})
        else:
            return jsonify({"message": "Invalid credentials", "status": 401})



    except Exception as e:
        return jsonify({"message": "Login failed", "status": 500})

@app.route('/getAlluser',methods=['GET'])
def get_All_users():
    try:

        return get_all_users()

    except Exception as e:
        return jsonify({"message": e, "status": 500})


@app.route('/getspecificuser',methods=['POST'])
def get_Specific_user():
    try:

        userId=request.form["user_Id"]
        user=getspecificuser(userId=userId)

        return user


    except Exception as e:
        return jsonify({"message" : e ,"status" : 400})



@app.route('/approveuser', methods=['PATCH'])
def approve_user():
    try:

        userId = request.form['user_id']  

        isUserApproved = update_approve_user(userId=userId )

        if isUserApproved:
            return jsonify({"message": f"User Approved Successfully ${userId}, ${isUserApproved}", "status": 200}), 200
        else:
            return jsonify({"message": f"User Not Found or Already Approved {userId} , {isUserApproved}", "status": 404}), 404

    except Exception as e:
        return jsonify({"message": str(e), "status": 400}), 400


@app.route('/createproduct',methods=['POST'])
def create_product():
    try:

        product_name = request.form['product_name']
        product_price = request.form['product_price']
        product_category = request.form['product_category']
        product_quantity = request.form['product_quantity']

        response=createProduct(product_name=product_name,product_price=product_price,product_category=product_category,product_quantity=product_quantity)

        return response

    except Exception as e:
        return jsonify({"message": "Product creation failed", "status": 500})

@app.route('/getallproducts',methods=['GET'])
def getallproducts():
    try:
        return get_all_products()

    except Exception as e:
        return jsonify({"message": e, "status": 500})




@app.route('/getspecificproduct',methods=['POST'])
def getspecificproduct():
    try:
        productId=request.form["product_Id"]
        product=getspecificproductfromdb(productId=productId)

        return product


    except Exception as e:
        return jsonify({"message" : e ,"status" : 400})


@app.route('/createorder',methods=['POST'])
def create_order():

    try:
        user_id = request.form['user_id']
        product_id = request.form['product_id']
        isApproved = request.form['isApproved']
        order_quantity = request.form['order_quantity']
        order_price= request.form['order_price']
        total_amount = request.form['total_amount']
        ordered_product_name = request.form['ordered_product_name']
        user_name = request.form['user_name']
        message = request.form['message']
        category = request.form['category']


        response=createOrder(user_id=user_id,product_id=product_id,isApproved=isApproved,order_quantity=order_quantity,order_price=order_price,total_amount=total_amount,ordered_product_name=ordered_product_name,user_name=user_name,message=message,category=category)
        return response

    except Exception as e:
        return jsonify({"message": e, "status": 500})



@app.route('/getallorders',methods=['GET'])
def getallorders():
    try:
        return get_all_orders()

    except Exception as e:
        return jsonify({"message": str(e), "status": 500})




@app.route('/getspecificorder',methods=['POST'])
def get_specific_order():
    try:
        orderId=request.form["order_Id"]
        order=getspecificorder(orderId=orderId)

        return order


    except Exception as e:
        return jsonify({"message" : e ,"status" : 400})


@app.route('/createsellorder',methods=['POST'])
def create_sell_order():
    try:

        product_id = request.form['product_id']
        quantity = request.form['quantity']
        remaining_stock = request.form['remaining_stock']
        total_amount = request.form['total_amount']
        price= request.form['price']
        product_name = request.form['product_name']
        user_name= request.form['user_name']
        user_id = request.form['user_id']


        response=createsellorder(product_id=product_id,quantity=quantity,remaining_stock=remaining_stock,total_amount=total_amount,price=price,product_name=product_name,user_name=user_name,user_id=user_id)
        return response

    except Exception as e:
        return jsonify({"message": e, "status": 500})




@app.route('/getallsells',methods=['GET'])
def getallsells():
    try:
        return get_all_sells()

    except Exception as e:
        return jsonify({"message": str(e), "status": 500})



@app.route('/getspecificsell',methods=['POST'])
def get_specific_sell():
    try:
        sellId=request.form["sell_Id"]
        sell=getspecificsell(sellId=sellId)

        return sell


    except Exception as e:
        return jsonify({"message" : e ,"status" : 400})




@app.route('/createAvailablestock',methods=['POST'])
def create_avilable_stock():
    try:
        product_id = request.form['product_id']
        product_name = request.form['product_name']
        product_price = request.form['product_price']
        product_category = request.form['product_category']
        product_quantity = request.form['product_quantity']
        user_id = request.form['user_id']
        user_name = request.form['user_name']


        response=createAvailablestock(product_id=product_id,product_name=product_name,product_price=product_price,product_category=product_category,product_quantity=product_quantity,user_id=user_id,user_name=user_name)
        return response


    except Exception as e:
        return jsonify({"message": e, "status": 500})







@app.route('/getallavilablestock',methods=['GET'])
def getallavilablestock():
    try:
        return get_all_avilable_stock()

    except Exception as e:
        return jsonify({"message": str(e), "status": 500})








@app.route('/getspecificavilablestock',methods=['POST'])
def get_specific_avilable_stock():
    try:
        productId=request.form["product_Id"]
        avilablestock=getspecificavilablestock(productId=productId)

        return avilablestock


    except Exception as e:
        return jsonify({"message" : e ,"status" : 400})




@app.route('/updateproduct',methods=['PATCH'])
def update_products_details():
    try:
        productId=request.form['product_Id']
        form_data = request.form.to_dict()

        isProductUpdated=updateproductdetails(productId=productId,**form_data)

        return jsonify({"message": "Product Updated", "status": 200})

    except Exception as e:
        return jsonify({"message" : e ,"status" : 400})

@app.route('/updateavilablestock',methods=['PATCH'])
def update_availablestock():
    try:
        productId=request.form['product_Id']
        form_data = request.form.to_dict()

        isProductUpdated=updateavilablestock(productId=productId,**form_data)

        return jsonify({"message": "Available stock Updated", "status": 200})

    except Exception as e:
        return jsonify({"message" : e ,"status" : 400})

@app.route('/updateorder',methods=['PATCH'])
def update_order_details():
    try:
        orderId=request.form['order_Id']
        form_data = request.form.to_dict()

        isOrderUpdated=updateorderdetails(orderId=orderId,**form_data)

        return jsonify({"message": "Order Updated", "status": 200})

    except Exception as e:
        return jsonify({"message" : e ,"status" : 400})

@app.route('/updatesellorder',methods=['PATCH'])
def update_sell_order_details():
    try:
        sellId=request.form['sell_Id']
        form_data = request.form.to_dict()

        isOrderUpdated=updatesellorderdetails(sellId=sellId,**form_data)

        return jsonify({"message": "Sell Order Updated", "status": 200})

    except Exception as e:
        return jsonify({"message" : e ,"status" : 400})




@app.route('/updateusersir', methods=['PATCH'])
def updateUserSir():
    try:

        if request.is_json:
            data = request.get_json()
        else:

            data = request.form.to_dict()

        if not data or 'user_Id' not in data:
            return jsonify({"message": "Missing user_Id", "status": 400}), 400

        user_id = data['user_Id']
        update_fields = {k: v for k, v in data.items() if k != 'user_Id'}

        response = updateuserSirLogic(user_id, update_fields)

        return jsonify({"message": response, "status": 200})

    except Exception as e:
        return jsonify({"message": str(e), "status": 500})





@app.route('/updateproductsir',methods=['PATCH'])
def updateProductSir():


    try:
        product_id=request.form['product_Id']

        updateProduct={}

        for key,value in request.form.items():
            if key !="product_Id":
                updateProduct[key]=value

        response=updateproductSirLogic(product_id=product_id,updateProduct=updateProduct)

        return jsonify({"message": response,"status":200})
    except Exception as e:
        return jsonify({"message":str(e),"status":500})


@app.route('/updateordersir',methods=['PATCH'])
def updateorderSir():
    try:

        order_id=request.form['order_Id']

        updateOrder={}

        for key,value in request.form.items():
            if key !='order_Id':
                updateOrder[key]=value


        response=updateorderSirLogic(order_id=order_id,updateOrder=updateOrder)

        return jsonify({"message":response,"status":200})
    except Exception as e:
        return jsonify({"message":e,"status":500})


@app.route('/updatesellordersir',methods=['PATCH'])
def updateSellsir():
    try:

        sell_id=request.form['sell_Id']

        updateSell={}

        for key,value in request.form.items():
            if key!='sell_id':
                updateSell[key]=value

        response=updatesellSirLogic(sell_id=sell_id,updateSell=updateSell)

        return jsonify({"message":response,"status":200})

    except Exception as e:
             return jsonify({"message":e,"status":500})

@app.route('/updateavilablestocksir', methods=['PATCH'])
def updateavilablestocksir():
    try:
        product_id = request.form['product_Id']
        updateAvilablestock = {}

        for key, value in request.form.items():
            if key != 'product_Id':
                updateAvilablestock[key] = value

        response = updateavilablestockSirLogic(product_id, updateAvilablestock)

        return jsonify({"message": response, "status": 200})

    except Exception as e:
        return jsonify({"message": str(e), "status": 500})


@app.route('/deleteuser',methods=['DELETE'])
def deleteuser():
    try:
        user_id=request.form['user_Id']

        response=deleteUserById(user_id)
        return jsonify({"message":response,"status":200})

    except Exception as e:
        return jsonify({"message":e,"status":500})

@app.route('/deleteproduct',methods=['DELETE'])
def deleteproduct():
    try:
        product_id=request.form['product_Id']

        response=deleteProductById(product_id=product_id)
        return jsonify({"message":response,"status":200})

    except Exception as e:
        return jsonify({"message":e,"status":500})

@app.route('/deleteorder',methods=['DELETE'])
def deleteorder():
    try:
        order_id=request.form['order_Id']

        response=deleteOrderById(order_id)
        return jsonify({"message":response,"status":200})

    except Exception as e:
        return jsonify({"message":e,"status":500})


@app.route('/deletesellorder',methods=['DELETE'])
def deletesellorder():
    try:
        sell_id=request.form['sell_Id']

        response=deleteSellHistoryById(sell_id)
        return jsonify({"message":response,"status":200})

    except Exception as e:
        return jsonify({"message":e,"status":500})



@app.route('/deleteavilablestock',methods=['DELETE'])
def deleteavilablestock():
    try:
        product_id=request.form['product_Id']

        response=deleteAvailableStockById(product_id=product_id)
        return jsonify({"message":response,"status":200})

    except Exception as e:
        return jsonify({"message":e,"status":500})






if __name__ == '__main__':
    createtable()
    app.run(debug=True)



