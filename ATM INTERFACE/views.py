from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Account, Transaction
from .forms import WithdrawForm

@login_required
def dashboard(request):
    account = Account.objects.get(user=request.user)
    return render(request, 'dashboard.html', {'balance': account.balance})

@login_required
def withdraw(request):
    account = Account.objects.get(user=request.user)
    if request.method == 'POST':
        form = WithdrawForm(request.POST)
        if form.is_valid():
            amount = form.cleaned_data['amount']
            if amount <= account.balance:
                account.balance -= amount
                account.save()
                Transaction.objects.create(account=account, amount=amount, transaction_type='Withdraw')
                return redirect('dashboard')
            else:
                form.add_error(None, "Insufficient balance")
    else:
        form = WithdrawForm()
    return render(request, 'withdraw.html', {'form': form})

@login_required
def transactions(request):
    account = Account.objects.get(user=request.user)
    txns = Transaction.objects.filter(account=account).order_by('-timestamp')
    return render(request, 'transactions.html', {'transactions': txns})