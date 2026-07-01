from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import or_
from rapidfuzz import process

app = Flask(__name__)

# -----------------------------
# Secret Key
# -----------------------------
app.secret_key = "transport_secret_key"

# -----------------------------
# SQLite Configuration
# -----------------------------
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///transport.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# ==========================================================
# DATABASE MODEL
# ==========================================================

class FAQ(db.Model):

    __tablename__ = "faq"

    id = db.Column(db.Integer, primary_key=True)

    vehicle = db.Column(db.String(50), nullable=False)

    category = db.Column(db.String(50), nullable=False)

    question = db.Column(db.String(300), nullable=False)

    answer = db.Column(db.Text, nullable=False)


# ===================================
# CUSTOMER QUERY TABLE
# ===================================

class CustomerQuery(db.Model):

    __tablename__ = "customer_query"

    id = db.Column(db.Integer, primary_key=True)

    vehicle = db.Column(db.String(50), nullable=False)

    category = db.Column(db.String(50), nullable=False)

    question = db.Column(db.String(300), nullable=False)

    answer = db.Column(db.Text)

    found = db.Column(db.Boolean, default=False)


# ==========================================================
# CREATE DATABASE
# ==========================================================

with app.app_context():
    db.create_all()


# ==========================================================
# HELPER FUNCTION
# ==========================================================

def get_categories():

    return [

        "Booking",

        "Cancellation",

        "Reschedule"

    ]


# ==========================================================
# HOME PAGE
# ==========================================================

@app.route("/")
def home():

    vehicles = [

        {
            "name": "Truck",
            "icon": "🚛"
        },

        {
            "name": "Lorry",
            "icon": "🚚"
        },

        {
            "name": "Bus",
            "icon": "🚌"
        },

        {
            "name": "Mini Van",
            "icon": "🚐"
        }

    ]

    return render_template(

        "home.html",

        vehicles=vehicles

    )


# ==========================================================
# VEHICLE PAGE
# ==========================================================

@app.route("/vehicle/<vehicle>")
def vehicle(vehicle):

    categories = get_categories()

    return render_template(

        "vehicle.html",

        vehicle=vehicle,

        categories=categories

    )
# ==========================================================
# FAQ PAGE
# ==========================================================

@app.route("/faq/<vehicle>/<category>")
def faq(vehicle, category):

    categories = [
        "Booking",
        "Cancellation",
        "Reschedule"
    ]

    faqs = FAQ.query.filter_by(
        vehicle=vehicle,
        category=category
    ).all()

    return render_template(
        "faq.html",
        vehicle=vehicle,
        category=category,
        categories=categories,
        faqs=faqs
    )

# ==========================================================
# SEARCH FAQ
# ==========================================================

@app.route("/search", methods=["POST"])
def search():

    vehicle = request.form["vehicle"]
    category = request.form["category"]
    keyword = request.form["keyword"]

    faqs = FAQ.query.filter(
        FAQ.vehicle == vehicle,
        FAQ.category == category,
        FAQ.question.ilike(f"%{keyword}%")
    ).all()

    return jsonify([
        {
            "id": faq.id,
            "question": faq.question
        }
        for faq in faqs
    ])


# ==========================================================
# GET ANSWER
# ==========================================================

@app.route("/answer/<int:id>")
def answer(id):

    faq = FAQ.query.get_or_404(id)

    return jsonify({

        "question": faq.question,

        "answer": faq.answer

    })


# ==========================================================
# CHATBOT QUESTION
# ==========================================================

@app.route("/ask", methods=["POST"])
def ask():

    vehicle = request.form["vehicle"]
    category = request.form["category"]
    question = request.form["question"].strip()

    # Get all FAQs for selected vehicle and category
    faqs = FAQ.query.filter_by(
        vehicle=vehicle,
        category=category
    ).all()

    if not faqs:
        return jsonify({
            "status": "not_found",
            "answer": "No FAQs are available for this category."
        })

    # Create searchable text (question + answer)
    search_data = {}

    for faq in faqs:
        search_text = (faq.question + " " + faq.answer).lower()
        search_data[search_text] = faq

    # Find best match
    match = process.extractOne(
        question.lower(),
        list(search_data.keys())
    )

    if match and match[1] >= 60:

        matched_faq = search_data[match[0]]

        customer = CustomerQuery(
            vehicle=vehicle,
            category=category,
            question=question,
            answer=matched_faq.answer,
            found=True
        )

        db.session.add(customer)
        db.session.commit()

        return jsonify({
            "status": "found",
            "answer": matched_faq.answer
        })

    else:

        customer = CustomerQuery(
            vehicle=vehicle,
            category=category,
            question=question,
            answer="",
            found=False
        )

        db.session.add(customer)
        db.session.commit()

        return jsonify({
            "status": "not_found",
            "answer":
            """
            Sorry! We couldn't find an answer for your query.<br><br>

            Please contact our Customer Care.<br><br>

            📞 +91 9xxxxxxxxx<br>

            📧 support@transport.com
            """
        })
# ==========================================================
# ADMIN LOGIN
# ==========================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":

            session["admin"] = True

            return redirect(url_for("admin"))

        return render_template(
            "login.html",
            error="Invalid Username or Password"
        )

    return render_template("login.html")


# ==========================================================
# ADMIN DASHBOARD
# ==========================================================

@app.route("/admin")
def admin():

    if not session.get("admin"):

        return redirect(url_for("login"))

    total_faqs = FAQ.query.count()

    truck = FAQ.query.filter_by(vehicle="Truck").count()

    lorry = FAQ.query.filter_by(vehicle="Lorry").count()

    bus = FAQ.query.filter_by(vehicle="Bus").count()

    mini_van = FAQ.query.filter_by(vehicle="Mini Van").count()

    faqs = FAQ.query.order_by(
        FAQ.vehicle,
        FAQ.category
    ).all()

    return render_template(

        "admin.html",

        total_faqs=total_faqs,

        truck=truck,

        lorry=lorry,

        bus=bus,

        mini_van=mini_van,

        faqs=faqs

    )


# ==========================================================
# LOGOUT
# ==========================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("home"))


# ==========================================================
# ERROR PAGE
# ==========================================================

@app.errorhandler(404)
def page_not_found(e):

    return render_template("404.html"), 404


# ==========================================================
# MAIN
# ==========================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )