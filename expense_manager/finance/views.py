from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from datetime import date

from .models import Transaction, Category
from .forms import TransactionForm, CategoryForm
from .utils import export_to_csv


# Dashboard view
@login_required
def dashboard(request):
    income = Transaction.objects.filter(
        user=request.user, type="income"
    ).aggregate(Sum("amount"))["amount__sum"] or 0

    expense = Transaction.objects.filter(
        user=request.user, type="expense"
    ).aggregate(Sum("amount"))["amount__sum"] or 0

    balance = income - expense

    recent_tx = Transaction.objects.filter(user=request.user).order_by("-date")[:5]

    return render(request, "finance/dashboard.html", {
        "income": income,
        "expense": expense,
        "balance": balance,
        "recent_tx": recent_tx,
    })

# Add transaction
@login_required
def add_transaction(request):
    if request.method == "POST":
        form = TransactionForm(request.POST, user=request.user)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect("dashboard")
    else:
        form = TransactionForm(user=request.user)

    return render(request, "finance/add_transaction.html", {"form": form})



# List all transactions
@login_required
def transactions_list(request):
    tx = Transaction.objects.filter(user=request.user).order_by("-date")
    return render(request, "finance/transactions_list.html", {"transactions": tx})


# Manage categories
@login_required
def manage_categories(request):
    cats = Category.objects.filter(user=request.user)
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            c = form.save(commit=False)
            c.user = request.user
            c.save()
            return redirect("manage_categories")
    else:
        form = CategoryForm()

    return render(request, "finance/categories.html", {"categories": cats, "form": form})


# Reports
@login_required
def reports(request):
    tx = Transaction.objects.filter(user=request.user)
    year = request.GET.get("year")
    month = request.GET.get("month")

    if year:
        tx = tx.filter(date__year=year)
    if month:
        tx = tx.filter(date__month=month)

    income = tx.filter(type="income").aggregate(Sum("amount"))["amount__sum"] or 0
    expense = tx.filter(type="expense").aggregate(Sum("amount"))["amount__sum"] or 0

    return render(request, "finance/reports.html", {
        "transactions": tx,
        "income": income,
        "expense": expense,
    })


# Export CSV
@login_required
def export_csv(request):
    tx = Transaction.objects.filter(user=request.user)
    return export_to_csv(tx)


# Charts page
@login_required
def charts(request):
    return render(request, "finance/charts.html")
