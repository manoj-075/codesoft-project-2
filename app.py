from flask import Flask, render_template, request
from model import get_news  # import the get_news function

app = Flask(__name__)

@app.route("/")
def dashboard():
    news_list = get_news()
    print("NEWS LIST:", news_list)   # <-- add this line
    return render_template("dashboard.html", news_list=news_list)


@app.route("/calculator", methods=["GET", "POST"])
def calculator():
    chart_data = None
    total_sales = total_profit = total_investment = 0

    if request.method == "POST":
        tv = float(request.form["tv"])
        radio = float(request.form["radio"])
        newspaper = float(request.form["newspaper"])

        total_investment = tv + radio + newspaper
        total_sales = (tv * 2) + (radio * 3) + (newspaper * 1.5)
        total_profit = total_sales - total_investment

        chart_data = [
            round(total_investment, 2),
            round(total_sales, 2),
            round(total_profit, 2)
        ]

    return render_template(
        "calculator.html",
        chart_data=chart_data,
        total_sales=round(total_sales, 2),
        total_profit=round(total_profit, 2),
        total_investment=round(total_investment, 2)
    )

if __name__ == "__main__":
    app.run(debug=True)
