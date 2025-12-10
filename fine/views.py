from django.shortcuts import render, redirect, get_object_or_404
from .models import Fine, Payment
from .forms import FineForm, PaymentForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required
def fine_list(request):
    fines = Fine.objects.filter(student=request.user)
    return render(request, 'fine/fine_list.html', {'fines': fines})

@login_required
def fine_create(request):
    if request.method == 'POST':
        form = FineForm(request.POST)
        if form.is_valid():
            fine = form.save(commit=False)
            fine.student = request.user
            fine.save()
            messages.success(request, "Fine created successfully")
            return redirect('fine_list')
    else:
        form = FineForm()
    return render(request, 'fine/fine_form.html', {'form': form})

@login_required
def fine_edit(request, pk):
    fine = get_object_or_404(Fine, id=pk)
    if request.method == 'POST':
        form = FineForm(request.POST, instance=fine)
        if form.is_valid():
            form.save()
            messages.success(request, "Fine updated successfully")
            return redirect('fine_list')
    else:
        form = FineForm(instance=fine)
    return render(request, 'fine/fine_form.html', {'form': form})

@login_required
def fine_delete(request, pk):
    fine = get_object_or_404(Fine, id=pk)
    if request.method == 'POST':
        fine.delete()
        messages.success(request, "Fine deleted successfully")
        return redirect('fine_list')
    return render(request, 'fine/fine_confirm_delete.html', {'fine': fine})

@login_required
def fine_detail(request, pk):
    fine = get_object_or_404(Fine, id=pk)
    return render(request, 'fine/fine_detail.html', {'fine': fine})

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')
