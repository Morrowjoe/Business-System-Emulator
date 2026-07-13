"""Company CRUD routes for the simulator."""

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import login_required

from models import Company, db

companies_bp = Blueprint("companies", __name__, url_prefix="/companies")


@companies_bp.get("")
@login_required
def list_companies():
    """Show all companies."""
    session = db.session_factory()
    try:
        companies = session.query(Company).order_by(Company.id).all()
        return render_template("companies.html", companies=companies, title="Companies")
    finally:
        session.close()


@companies_bp.route("/new", methods=["GET", "POST"])
@login_required
def create_company():
    """Create a new company."""
    if request.method == "POST":
        session = db.session_factory()
        try:
            company = Company(
                name=request.form.get("name", "").strip(),
                industry=request.form.get("industry", "general").strip(),
                cash=int(request.form.get("cash", 100000) or 100000),
                revenue=int(request.form.get("revenue", 0) or 0),
                expenses=int(request.form.get("expenses", 0) or 0),
                profit=int(request.form.get("profit", 0) or 0),
                inventory=int(request.form.get("inventory", 0) or 0),
                product_price=int(request.form.get("product_price", 100) or 100),
                employees=int(request.form.get("employees", 50) or 50),
                reputation=int(request.form.get("reputation", 50) or 50),
                market_share=int(request.form.get("market_share", 0) or 0),
                marketing_budget=int(request.form.get("marketing_budget", 5000) or 5000),
                research_budget=int(request.form.get("research_budget", 5000) or 5000),
                risk_level=int(request.form.get("risk_level", 3) or 3),
                loan_balance=int(request.form.get("loan_balance", 0) or 0),
            )
            session.add(company)
            session.commit()
            flash("Company created successfully.", "success")
            return redirect(url_for("companies.list_companies"))
        finally:
            session.close()

    return render_template("company_form.html", company=None, title="New Company")


@companies_bp.route("/<int:company_id>/edit", methods=["GET", "POST"])
@login_required
def edit_company(company_id):
    """Edit an existing company."""
    session = db.session_factory()
    try:
        company = session.get(Company, company_id)
        if company is None:
            abort(404)
        if request.method == "POST":
            company.name = request.form.get("name", company.name).strip()
            company.industry = request.form.get("industry", company.industry).strip()
            company.cash = int(request.form.get("cash", company.cash) or company.cash)
            company.revenue = int(request.form.get("revenue", company.revenue) or company.revenue)
            company.expenses = int(request.form.get("expenses", company.expenses) or company.expenses)
            company.profit = int(request.form.get("profit", company.profit) or company.profit)
            company.inventory = int(request.form.get("inventory", company.inventory) or company.inventory)
            company.product_price = int(request.form.get("product_price", company.product_price) or company.product_price)
            company.employees = int(request.form.get("employees", company.employees) or company.employees)
            company.reputation = int(request.form.get("reputation", company.reputation) or company.reputation)
            company.market_share = int(request.form.get("market_share", company.market_share) or company.market_share)
            company.marketing_budget = int(request.form.get("marketing_budget", company.marketing_budget) or company.marketing_budget)
            company.research_budget = int(request.form.get("research_budget", company.research_budget) or company.research_budget)
            company.risk_level = int(request.form.get("risk_level", company.risk_level) or company.risk_level)
            company.loan_balance = int(request.form.get("loan_balance", company.loan_balance) or company.loan_balance)
            session.commit()
            flash("Company updated successfully.", "success")
            return redirect(url_for("companies.list_companies"))

        return render_template("company_form.html", company=company, title="Edit Company")
    finally:
        session.close()


@companies_bp.route("/<int:company_id>/delete", methods=["POST"])
@login_required
def delete_company(company_id):
    """Delete a company."""
    session = db.session_factory()
    try:
        company = session.get(Company, company_id)
        if company is None:
            abort(404)
        session.delete(company)
        session.commit()
        flash("Company deleted successfully.", "success")
    finally:
        session.close()

    return redirect(url_for("companies.list_companies"))
