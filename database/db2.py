import pymysql
from pymysql import MySQLError

def db_connect():
    try:
        return pymysql.connect(
            host='localhost',
            user='root',
            password= 'qwerty',
            database= 'kvalik',
            cursorclass= pymysql.cursors.DictCursor,
            autocommit= True
        )
    except MySQLError as e:
        print('шибка подключения', e)
        return False
    
def check_login(username, password):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
SELECT
u.user_id, 
r.name as role, 
u.fullname as full_name
from users u
join roles r on r.role_id = u.role_id
where username = %s and password = %s
""", (username, password))
            return cursor.fetchone()
    finally:
        db.close()

def all_menu_items():
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
SELECT
i.item_id, 
i.item_name,
i.item_price, 
i.description,
i.image,
i.category,
i.discount
from items i
""")
            return cursor.fetchall()
    finally:
        db.close()

def one_menu_items(item_id):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
SELECT
i.item_id, 
i.item_name,
i.item_price, 
i.description,
i.image,
i.category
from items i
where i.item_id = %s
""", (item_id,))
            return cursor.fetchone()
    finally:
        db.close()

def add_menu_item(name, category, description, price):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
INSERT INTO items (item_name, category, description, item_price)
VALUES(%s, %s, %s, %s)
""", (name, category, description, price))
            return True
    except Exception as e:
        print('ошибка добавления товара', e)
        return False
    finally:
        db.close()

def edit_menu_item(item_id, name, category, description, price):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
UPDATE items SET
item_name = %s,
category = %s,
description = %s,
item_price = %s
where item_id = %s
""", (name, category, description, price, item_id))
            return True
    except Exception as e:
        print('ошибка редактирования товара', e)
        return False
    finally:
        db.close()

def delete_menu_item(item_id):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""SELECT COUNT(*) from orders where item_id = %s""", (item_id,))
            result = cursor.fetchone()
            if list(result.values())[0]:
                return False, 'ошибка товар уже в заказе - удалить нельзя'
            cursor.execute("""DELETE from items where item_id = %s""", (item_id,))
            return True, ''
    except Exception as e:
        print('ошибка удаления товара', e)
        return False, str(e)
    finally:
        db.close()



def all_orders():
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
SELECT 
o.order_id,
o.order_place,
o.status,
o.order_date,
o.total_amount,
u.fullname as full_name,
i.item_name
from orders o
left join users u on u.user_id = o.user_id
left join items i on i.item_id = o.item_id
order by o.order_id desc
""")
            return cursor.fetchall()
    finally:
        db.close()

def all_orders_by_client(user_id):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
SELECT 
o.order_id,
o.order_place,
o.status,
o.order_date,
o.total_amount,
i.item_name as name
from orders o
join items i on i.item_id = o.item_id
where o.user_id = %s
order by o.order_id desc
""", (user_id,))
            return cursor.fetchone()
    finally:
        db.close()

def one_order(order_id):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""SELECT * from orders where order_id = %s""", (order_id,))
            return cursor.fetchone()
    finally:
        db.close()

def add_order(order_place, status, order_date):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
INSERT INTO orders(order_place, status, order_date)
VALUES(%s, %s, %s)
""", (order_place, status, order_date))
            return True
    except Exception as e:
        print('ошибка добавления заказа', e)
        return False
    finally:
        db.close()

def edit_order(order_id, order_place, status, order_date):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
UPDATE orders set
order_place = %s,
status = %s,
order_date = %s
where order_id = %s
""", (order_place, status, order_date, order_id))
            return True
    except Exception as e:
        print('ошибка редактирования заказа', e)
        return False
    finally:
        db.close()

def delete_order(order_id):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""DELETE from orders where order_id = %s""", (order_id,))
            return True
    except Exception as e:
        print('ошибка удаления заказа', e)
        return False
    finally:
        db.close()

def add_item(user_id, item_id, order_place, order_date, quantity, total_amount):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
INSERT INTO orders(user_id, item_id, order_place, order_date, status, quantity, total_amount)
VALUES(%s, %s, %s, %s, 'в обработке', %s, %s)
""", (user_id, item_id, order_place, order_date, quantity, total_amount))
            return True
    except Exception as e:
        print('ошибка добавления заказа', e)
        return False
    finally:
        db.close()