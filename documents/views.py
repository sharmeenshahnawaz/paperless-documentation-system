from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Document
from .forms import DocumentForm


# =========================
# ROLE DASHBOARD
# =========================
@login_required
def dashboard(request):
    role = request.user.userprofile.role

    # BASE QUERY
    if role == 'admin':
        base_docs = Document.objects.all()

    elif role == 'student':
        base_docs = Document.objects.filter(uploaded_by=request.user)

    elif role == 'staff':
        base_docs = Document.objects.filter(forwarded_to='staff')

    elif role == 'manager':
        base_docs = Document.objects.filter(forwarded_to='manager')

    else:
        base_docs = Document.objects.none()

    # STATS
    total_docs = base_docs.count()
    pending = base_docs.filter(status='Pending').count()
    forwarded = base_docs.filter(status='Forwarded').count()
    approved = base_docs.filter(status='Approved').count()
    rejected = base_docs.filter(status='Rejected').count()

    return render(request, 'documents/dashboard.html', {
        'role': role,
        'docs': base_docs,
        'total_docs': total_docs,
        'pending': pending,
        'forwarded': forwarded,
        'approved': approved,
        'rejected': rejected,
    })
    
        

    
       


# =========================
# DOCUMENT LIST
# =========================
@login_required
def document_list(request):
    role = request.user.userprofile.role

    # Get search value from URL (?search=abc)
    search_query = request.GET.get('search', '')

    # ROLE-BASED FILTERING
    if role == 'admin':
        docs = Document.objects.all()

    elif role == 'student':
        docs = Document.objects.filter(uploaded_by=request.user)

    elif role == 'staff':
        docs = Document.objects.filter(forwarded_to='staff')

    elif role == 'manager':
        docs = Document.objects.filter(forwarded_to='manager')

    else:
        docs = Document.objects.none()

    # SEARCH FILTER (title search)
    if search_query:
        docs = docs.filter(title__icontains=search_query)

    return render(request, 'documents/list.html', {
        'docs': docs,
        'role': role,
        'search_query': search_query
    })
    

    
        
    


# =========================
# UPLOAD DOCUMENT (STUDENT ONLY)
# =========================
@login_required
def upload_document(request):
    if request.user.userprofile.role != 'student':
        return redirect('dashboard')

    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save(commit=False)
            doc.uploaded_by = request.user
            doc.status = 'Pending'
            doc.forwarded_to = 'staff'
            doc.save()
            return redirect('document_list')
    else:
        form = DocumentForm()

    return render(request, 'documents/upload.html', {'form': form})


# =========================
# FORWARD DOCUMENT
# =========================
@login_required
def forward_document(request, doc_id):
    doc = get_object_or_404(Document, id=doc_id)
    role = request.user.userprofile.role

    if role == 'student':
        doc.forwarded_to = 'staff'
        doc.status = 'Forwarded'

    elif role == 'staff':
        doc.forwarded_to = 'manager'
        doc.status = 'Forwarded'

    else:
        return redirect('dashboard')

    doc.save()
    return redirect('dashboard')


# =========================
# APPROVE / REJECT (MANAGER)
# =========================
@login_required
def approve_document(request, doc_id):
    if request.user.userprofile.role != 'manager':
        return redirect('dashboard')

    doc = get_object_or_404(Document, id=doc_id)
    doc.status = 'Approved'
    doc.save()
    return redirect('dashboard')


@login_required
def reject_document(request, doc_id):
    if request.user.userprofile.role != 'manager':
        return redirect('dashboard')

    doc = get_object_or_404(Document, id=doc_id)
    doc.status = 'Rejected'
    doc.save()
    return redirect('dashboard')