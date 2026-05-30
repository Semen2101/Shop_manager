from  flask import Flask, render_template, request, redirect
import sqlite3

DB_path = r"C:\Users\Semen\Desktop\Sql\db.shop.db"

app = Flask(__name__)

@app.route("/") 

def index() :
    return render_template("index.html")
@app.route("/products", methods=["GET", "POST"])

def df_products() :
    conn = sqlite3.connect(DB_path)
    conn.row_factory = sqlite3.Row

    curs = conn.cursor()

    if request.method == "POST" :
        action = request.form.get("action")

        if action == "add" :
            name = request.form.get("name")
            price = request.form.get("price")
            category = request.form.get("category_id")

            curs.execute("""INSERT INTO products (name, price, category_id) VALUES (?,?,?)""", (name, price, category))
            conn.commit()

            return redirect("/products")
        else :
            name = request.form.get("name")

            curs.execute("""DELETE FROM products WHERE name = ?""", (name,))
            conn.commit()

            return redirect("/products")

    categories = curs.execute(
        "SELECT * FROM CATEGORIES"
    ).fetchall()

    products = curs.execute("""
    SELECT products.*, categories.title as category
    FROM products
    LEFT JOIN categories
    ON products.category_id = categories.id
    """).fetchall()
    conn.close()

    print(products)

    return render_template("products.html", products = products, categories = categories)

@app.route("/categories", methods=["GET", "POST"]) 
    
def df_categories() :
    conn = sqlite3.connect(DB_path)
    conn.row_factory = sqlite3.Row

    curs = conn.cursor()

    if request.method == "POST":
        action = request.form.get("action")

        if action == "add" :

            title = request.form.get("title")

            curs.execute("""INSERT INTO categories (title) VALUES (?)""", (title,))
            conn.commit()

            return redirect("/categories")
        else :
            title = request.form.get("title")

            curs.execute("""DELETE FROM categories WHERE title = ?""", (title,))

            conn.commit()
            return redirect("/categories") 

    categori_select = curs.execute(
       """SELECT * FROM categories"""
    ).fetchall()
    conn.close()
    return render_template("categories.html", categories = categori_select)

@app.route("/users", methods = ["GET", "POST"])
    
def df_users() :
    conn = sqlite3.connect(DB_path)
    conn.row_factory = sqlite3.Row

    curs = conn.cursor()

    if request.method == "POST" :
        action = request.form.get("action")

        if action == "add" :
            name = request.form.get("name")
            email = request.form.get("email")

            curs.execute("""INSERT INTO users (name, email) VALUES (?, ?)""", (name, email))
            conn.commit()

            return redirect("/users")
        else :
            email = request.form.get("email")

            curs.execute("""DELETE FROM users WHERE email = ?""", (email,))

            conn.commit()
            return redirect("/users")


    users = curs.execute(
        """SELECT * FROM users"""
    ).fetchall()

    conn.close()
    return render_template("users.html", users1 = users)

@app.route("/orders", methods = ["GET", "POST"])
    
def df_orders() :
    conn = sqlite3.connect(DB_path)
    conn.row_factory = sqlite3.Row

    curs = conn.cursor()

    if request.method == "POST":
        action = request.form.get("action")

        if action == "add" :
            user_id = request.form.get("user_id")
            product_id = request.form.get("product_id")
            quantity = request.form.get("quantity")

            curs.execute("""
                INSERT INTO orders (user_id, product_id, quantity) 
                VALUES (?, ?, ?)
            """, (user_id, product_id, quantity))
            conn.commit()
            
            return redirect("/orders")
        else :
            user_id = request.form.get("user_id")
            product_id = request.form.get("product_id")
            quantity = request.form.get("quantity")

            curs.execute("""DELETE FROM orders WHERE user_id = ? AND product_id = ? AND quantity = ?""",
            (user_id, product_id, quantity))
            conn.commit()
            
            return redirect("/orders")

    products = curs.execute("SELECT id, name FROM products").fetchall()

    users = curs.execute("SELECT id, name FROM users").fetchall()

    orders = curs.execute("""
        SELECT orders.id,
               users.name as user_name,
               products.name as product_name,
               orders.quantity
        FROM orders
        JOIN users ON orders.user_id = users.id
        JOIN products ON orders.product_id = products.id
    """).fetchall()
    conn.close()
    
    return render_template("orders.html", orders = orders, users = users, products = products)

if __name__ == "__main__":
    app.run(debug=True)