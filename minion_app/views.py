from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from .models import User, Departemen 

@login_required
def dashboard(request):
    u = request.user
    ctx = {}

    if u.role == 'GRU':
        can_view_all, show_gaji, show_status, show_aksi, show_moon_btn = True, True, True, True, True
    elif u.role == 'NEFARIO':
        can_view_all, show_gaji, show_status, show_aksi, show_moon_btn = True, True, True, False, False
    elif u.role == 'LEADER':
        can_view_all, show_gaji, show_status, show_aksi, show_moon_btn = True, False, False, False, False
    else:
        can_view_all, show_gaji, show_status, show_aksi, show_moon_btn = False, True, True, False, False

    if can_view_all:
        data = User.objects.filter(role='MINION').select_related('departemen').order_by('nip')
        
        list_pencarian = request.GET.getlist('search')
        cari = ''
        for p in list_pencarian:
            if p.strip():
                cari = p.strip()
                break

        f_divisi = request.GET.getlist('divisi') 
        f_misi = request.GET.getlist('misi')
        f_status = request.GET.getlist('status')

        if cari:
            if cari.isdigit():
                data = data.filter(nip=cari)
            else:
                data = data.filter(
                    Q(first_name__icontains=cari) | 
                    Q(last_name__icontains=cari) |
                    Q(username__icontains=cari) |
                    Q(departemen__nama__icontains=cari)
                )

        if f_divisi:
            data = data.filter(departemen__id__in=f_divisi)
        if f_misi:
            data = data.filter(misi__in=f_misi)
        if f_status:
            data = data.filter(status_kerja__in=f_status)

        mode_test = request.GET.get('mode', '') 

        if mode_test == 'load_all':
            ctx['minions'] = data 
            ctx['is_paginated'] = False 
            ctx['total_data'] = data.count()
        else:
            paginator = Paginator(data, 20)
            page_obj = paginator.get_page(request.GET.get('page'))
            ctx['minions'] = page_obj
            ctx['is_paginated'] = True
            ctx['total_data'] = paginator.count
        
        ctx['opsi_divisi'] = Departemen.objects.all()
        ctx['opsi_misi'] = User.objects.values_list('misi', flat=True).distinct().exclude(misi="")
        ctx['opsi_status'] = ['BEKERJA', 'LIBUR', 'DIPECAT']
        
        ctx['search_query'] = cari
        ctx['selected_divisi'] = [int(x) for x in f_divisi]
        ctx['selected_misi'] = f_misi
        ctx['selected_status'] = f_status

    ctx.update({
        'user': u, 
        'can_view_all': can_view_all, 
        'show_gaji': show_gaji,
        'show_status': show_status, 
        'show_aksi': show_aksi, 
        'show_moon_btn': show_moon_btn
    })

    return render(request, 'dashboard.html', ctx)

@login_required
def ubah_status(request, user_id, status_baru):
    if request.user.role == 'GRU':
        t = get_object_or_404(User, id=user_id)
        t.status_kerja = status_baru
        t.save()
    return redirect('dashboard')

@login_required
def curi_bulan(request):
    if request.user.role == 'GRU': 
        return render(request, 'moon.html')
    return redirect('dashboard')