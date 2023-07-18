from cs50 import SQL
from flask import Flask, flash, render_template, redirect, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
from datetime import datetime
import calendar
import requests
import re

from helpers import login_required, isDigit, Currency_convertor, currencies, usd

app = Flask(__name__)

db = SQL("sqlite:///project.db")
app.jinja_env.filters["usd"] = usd

months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September',\
          'October', 'November', 'December']


# Get last date of month https://www.geeksforgeeks.org/python-program-to-find-last-date-of-month/
currentyear = datetime.today().strftime('%Y') # returns in STRING

# monthrange() gets the date range
# required of month








# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response




@app.route("/", methods=["GET", "POST"])
@login_required
def index():
    userid = session["user_id"]


    currentmonth = datetime.today().strftime('%-m') # 	Month as a decimal number.
    # The month index in the 'months' list is 1 less than its actual number
    month = months[int(currentmonth) - 1]

    registeredmonthnum = db.execute("SELECT month_registered FROM users WHERE id=(?)", userid)[0]["month_registered"]

    monthstodisplay = []
    for x in range(registeredmonthnum, int(currentmonth)):
        monthstodisplay.append(months[x - 1])


    row = db.execute("SELECT budget FROM users WHERE id=(?)", userid)
    budget = row[0]["budget"]



    if request.method == "POST":
        selectmonth = request.form.get("month") # in name form 'July'
        selectmonthnum = (months.index(selectmonth) + 1) #index of month + 1

        ''' Donut Chart'''
        rows = db.execute("SELECT * FROM transactions WHERE user_id = (?) AND month = (?) ORDER BY category",\
                           userid, selectmonthnum)


        # Create a dict of transactions in the current month
        transactdict = {}
        for row in rows:
            category = row["category"]
            amount = row["amount"]
            if category in transactdict:
                transactdict[category] += amount
            else:
                transactdict[category] = amount

        # Calculating overall budget balance
        for key, value in transactdict.items():
            if key == 'Salary':
                budget += value
            else:
                budget -= value



        '''Line Chart of consecutively added expenses'''
        transactlist = [(0, 0, 0)] # list of tuples (day, expenses, salary)

        # From line 26
        lastdayofmonth = calendar.monthrange(int(currentyear), selectmonthnum)[1]


        for i in range(1, lastdayofmonth+1):
            length = len(transactlist)
            rows = db.execute("SELECT * FROM transactions WHERE user_id=(?) AND month=(?) AND\
                            day=(?)", userid, currentmonth, i)

            # salary and expense of each previous day
            salary = transactlist[length - 1][2] # 3rd index
            expense = transactlist[length - 1][1] # 2nd index

            for row in rows:
                category = row["category"]
                amount = row["amount"]
                if category == 'Salary':
                    salary += amount
                else:
                    expense += amount

            transactlist.append((str(i), expense, salary))
            # Each tuple in this list corresponds to each day




        return render_template("index.html", monthstodisplay=monthstodisplay, transactdict=transactdict,\
                               month=month, budget=budget,transactlist=transactlist, lastdayofmonth=lastdayofmonth, \
                                length=length)





    if request.method == "GET":
        ''' Donut Chart'''
        rows = db.execute("SELECT * FROM transactions WHERE user_id = (?) AND month = (?) ORDER BY category", userid, currentmonth)


        # Create a dict of transactions in the current month
        transactdict = {}
        for row in rows:
            category = row["category"]
            amount = row["amount"]
            if category in transactdict:
                transactdict[category] += amount
            else:
                transactdict[category] = amount

        # Calculating overall budget balance
        for key, value in transactdict.items():
            if key == 'Salary':
                budget += value
            else:
                budget -= value



        '''Line Chart of consecutively added expenses'''
        transactlist = [(0, 0, 0)] # list of tuples (day, expenses, salary)
        currentday = datetime.today().strftime('%-d')

        for i in range(1, int(currentday)+1):
            length = len(transactlist)
            rows = db.execute("SELECT * FROM transactions WHERE user_id=(?) AND month=(?) AND\
                            day=(?)", userid, currentmonth, i)

            # salary and expense of each previous day
            salary = transactlist[length - 1][2] # 3rd index
            expense = transactlist[length - 1][1] # 2nd index

            for row in rows:
                category = row["category"]
                amount = row["amount"]
                if category == 'Salary':
                    salary += amount
                else:
                    expense += amount

            transactlist.append((str(i), expense, salary))
            # Each tuple in this list corresponds to each day
            print(transactlist[length][1])




        return render_template("index.html", monthstodisplay=monthstodisplay, transactdict=transactdict,\
                               month=month, budget=budget,transactlist=transactlist, currentday=currentday, length=length)






@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html")


    if request.method == "POST":
        username = request.form.get("username")
        checkusername = db.execute("SELECT * FROM users WHERE username=(?)", username)
        if len(checkusername) > 0:
            flash("This username has already been taken. Please try again.")

        password = request.form.get("password")
        passwordcfm = request.form.get("confirmation")
        if passwordcfm != password:
            flash("Passwords do not match. Please try again.")

        budget = int(request.form.get("budget"))
        if budget < 0:
            flash("Budget amount must be positive.")


        db.execute("INSERT INTO users (username, password_hash, budget, month_registered, day_registered)\
                   VALUES (?,?,?,?,?)", username, generate_password_hash(passwordcfm), budget,
                   datetime.today().strftime('%m'), datetime.today().strftime('%d'))

        return redirect("/")




@app.route("/login", methods=["GET", "POST"])
def login():
    # Forget any user_id
    session.clear()


    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        checkusername = db.execute("SELECT * FROM users WHERE username=(?)", username)

        if len(checkusername) != 1:
            flash("Username not found.")


        # Returns True if the password matched, False otherwise.
        if not check_password_hash(checkusername[0]["password_hash"], password):
            flash("Wrong password entered.")

        session["user_id"] = checkusername[0]["id"]

        return redirect("/")

    else:
        return render_template("login.html")



@app.route("/logout")
def logout():

    # Forget any user_id
    session.clear()

    return redirect("/")



@app.route("/track", methods=["GET", "POST"])
def track():

    userid = session["user_id"]

    currentmonth = datetime.today().strftime('%-m') # 	Month as a decimal number.
    currentday = datetime.today().strftime('%-d')
    # The month index in the 'months' list is 1 less than its actual number
    month = months[int(currentmonth) - 1]

    registeredmonthnum = db.execute("SELECT month_registered FROM users WHERE id=(?)", userid)[0]["month_registered"]

    monthstodisplay = []
    for x in range(registeredmonthnum, int(currentmonth)):
        monthstodisplay.append(months[x - 1])



    if request.method == "GET":
        i = 0

        return render_template("track.html", i=i, currentday=int(currentday), month=month, monthstodisplay=monthstodisplay)




    if request.method == "POST":
        i = 0

        if "monthtracked" in request.form:
            monthtracked = request.form["monthtracked"]
        else:
            monthtracked = 'world'


        if monthtracked in months and monthtracked != month:
            i = 1
            monthtrackednum = (months.index(monthtracked) + 1)
            lastdayoftrackedmonth = calendar.monthrange(int(currentyear), monthtrackednum)[1]

            return render_template("track.html", i=i, currentday=currentday, month=month, monthstodisplay=monthstodisplay, monthtrackednum=monthtrackednum,\
                               lastdayoftrackedmonth=lastdayoftrackedmonth)




        monthtrackednum = (months.index(monthtracked) + 1)
        daytracked = request.form.get("daytracked")

        lastdayofcurrentmonth = calendar.monthrange(int(currentyear), int(currentmonth))[1]

        amount = request.form.get("amount")
        if not isDigit(amount) or float(amount) <= 0:
            #isDigit is from helpers.py
            flash("Amount must be a positive number.")

        amount = float(amount)
        amount = float(format(amount, '.2f'))
        category = request.form.get("category")
        if not category:
            flash("Please choose a category.")
        #if category == 'Salary':
           # amount = 0 - amount

        db.execute("INSERT INTO transactions (user_id, category, amount, month, day)\
                   VALUES (?, ?, ?, ?, ?)", userid, category, amount, monthtrackednum,
                   int(daytracked))


        return render_template("track.html", i=i, currentday=int(currentday), month=month, monthstodisplay=monthstodisplay, lastdayofcurrentmonth=lastdayofcurrentmonth)


@app.route("/convert", methods=["GET", "POST"])
def convert():

    if request.method == "GET":
        return render_template("convert.html", currencies=currencies)

    if request.method == "POST":
        url = 'http://data.fixer.io/api/latest?access_key=960edd11c69695bbf921715daf993e93'
        c = Currency_convertor(url)

        # https://www.geeksforgeeks.org/python-regex-re-search-vs-re-findall/
        fromcurrency = request.form.get("currency1") # returns in form '[AOA] Angolan Kwanza'
        from_currency = re.findall('\\b[A-Z](?:[\\.&]?[A-Z]){1,7}\\b', fromcurrency)[0]

        tocurrency = request.form.get("currency2")
        to_currency = re.findall('\\b[A-Z](?:[\\.&]?[A-Z]){1,7}\\b', tocurrency)[0]

        amount1 = request.form.get("amount1")

        if not isDigit(amount1) or float(amount1) <= 0:
            flash("Please enter positive numbers to convert.")

        converted = c.convert(from_currency, to_currency, float(amount1)) # returns in form 'x' SGD = 'y' USD
        convertlist = [converted]
        length = len(convertlist)

        return render_template("/convert.html", currencies=currencies, convertlist=convertlist, length=length)




@app.route("/update", methods=["GET", "POST"])
def update():
    userid = session["user_id"]

    if request.method == "GET":
        return render_template("update.html")


    if request.method == "POST":
        newbudget = request.form.get("newbudget")
        if not isDigit(newbudget) or float(newbudget) <= 0:
            flash("Please enter a positive number.")


        db.execute("UPDATE users SET budget=(?) WHERE id=(?)", newbudget, userid)
        flash(f"Budget has been updated. New budget is now ${newbudget}!")

        return render_template("update.html")



@app.route("/history")
def history():
    userid = session["user_id"]

    rows = db.execute("SELECT * FROM transactions WHERE user_id=(?) ORDER BY month, day", userid)
    history = []

    # Creating transaction history
    for row in rows:
        if row["category"] == 'Salary':
            history.append({'Category': 'Income',
                           'Amount': row["amount"],
                           'Month': row["month"],
                           'Day': row["day"]})
        else:
            history.append({'Category': row["category"],
                             'Amount': row["amount"],
                             'Month': row["month"],
                             'Day': row["day"]})



    # Showing budget balance (copied fom /index)
    budget = db.execute("SELECT budget FROM users WHERE id=(?)", userid)[0]["budget"]

    transactdict = {}
    for row in rows:
        category = row["category"]
        amount = row["amount"]
        if category in transactdict:
            transactdict[category] += amount
        else:
            transactdict[category] = amount

        # Calculating overall budget balance
    for key, value in transactdict.items():
        if key == 'Salary':
            budget += value
        else:
            budget -= value


    return render_template("history.html", history=history, budget=budget)