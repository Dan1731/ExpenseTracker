from init_extension import db
import decimal
import pandas as pd
import plotly.express as px
from datetime import datetime
from decimal import Decimal
from models import User, ExpenseTrans, ExpenseCat
from sqlalchemy import text
from flask import Blueprint, render_template, request, redirect, url_for, session

dashboard = Blueprint("dashboard_route", __name__)

@dashboard.route('/dashboard', methods=['GET'])
def dashboard_view():
    if 'username' not in session: # Send back to login screen if the username is not present in the session variable
        return redirect(url_for("login_route.home"))

    username = session.get('username')

    user_id_query = text("""
    SELECT users.id
    FROM users
    WHERE users.username = :username
    """)

    user_id = db.session.execute(user_id_query, {"username" : username}).scalar()
    
    categories_query = text("""
    SELECT expense_cats.name, expense_cats.id
    FROM expense_cats
    WHERE expense_cats.user_id = :user_id OR
    expense_cats.user_id IS NULL
    """) # Categories that only the logged in user should have access to

    categories = db.session.execute(categories_query, {"user_id" : user_id}).mappings().all()

    conditions = ["expense_trans.user_id = :user_id"] # list of conditions
    parameters = {"user_id" : user_id} # dict of parameters, we will always need the user_id

    start_date = request.args.get('start_date', "")
    end_date = request.args.get('end_date', "")
    category = request.args.get('category', "")
    upper_amount = request.args.get('upper_amount', "")
    lower_amount = request.args.get('lower_amount', "")

    if start_date:
        conditions.append("expense_trans.expense_date >= :start_date")
        parameters["start_date"] = start_date

    if end_date:
        conditions.append("expense_trans.expense_date <= :end_date")
        parameters["end_date"] = end_date

    if category:
        conditions.append("expense_cats.id = :category")
        parameters["category"] = category

    if upper_amount:
        conditions.append("expense_trans.amount <= :upper_amount")
        parameters["upper_amount"] = upper_amount

    if lower_amount:
        conditions.append("expense_trans.amount >= :lower_amount")
        parameters["lower_amount"] = lower_amount

    clause = " AND ".join(conditions)

    query = text(f"""
        SELECT
        expense_trans.title, expense_trans.amount, expense_trans.expense_date,
        expense_cats.name AS cat_name
        FROM expense_trans
        JOIN expense_cats on expense_cats.id = expense_trans.category_id
        WHERE {clause}
        """
    )

    result = db.session.execute(query, params=parameters).mappings().all()

    df = pd.DataFrame(result, columns=['title', 'amount', 'expense_date', 'cat_name'])
    df["expense_date"] = pd.to_datetime(df["expense_date"]).dt.date
    legend_order = sorted(df['cat_name'].unique())
    total = df['amount'].sum()

    fig = px.bar(
        df,
        x='cat_name',
        y='amount',
        color='cat_name',
        hover_data=['expense_date'],
        labels={'cat_name': 'Category', 'amount': 'Expense Amount ($)'},
        category_orders={'cat_name': legend_order},
        title='Expenses by Category'
    )
    fig.update_layout(barmode='stack',
                        xaxis={'categoryorder' : 'total ascending'},
                        title_text='Total Expenses by Category',
                        title_x=0.5)

    fig.update_traces(marker_line_color="black",marker_line_width=1)
    barchart_html = fig.to_html(full_html=False, include_plotlyjs=True)

    pie_fig = px.pie(
        df,
        values='amount',
        names='cat_name',
        color='cat_name',
        labels={'cat_name': 'Category', 'amount': 'Category Expense Total ($)'},
        category_orders={'cat_name': legend_order}
    )
    
    pie_fig.update_layout(title_text='Share of Total Expenses by Category (%)', title_x=0.5)

    pie_fig.update_traces(marker_line_color="black",marker_line_width=1)
    piechart_html = pie_fig.to_html(full_html=False, include_plotlyjs=True)

    return render_template(
        'Dashboard/dashboard.html',
        barchart_html=barchart_html,
        piechart_html=piechart_html,
        start_date=start_date,
        end_date=end_date,
        lower_amount=lower_amount,
        upper_amount=upper_amount,
        categories=categories,
        total=f"{total:,.2f}")


