from django.shortcuts import render, get_object_or_404
from .models import Kino, Baho

def kino_list(request):
    kinolar = Kino.objects.all()
    return render(request, 'kino/list.html', {'kinolar': kinolar})


def kino_detail(request, pk):
    kino = get_object_or_404(Kino, pk=pk)

    if request.method == "POST":
        qiymat = request.POST.get("baho")
        if qiymat:
            Baho.objects.create(kino=kino, qiymat=int(qiymat))

    baholar = kino.baholar.all()
    orta = sum([b.qiymat for b in baholar]) / baholar.count() if baholar else 0

    return render(request, 'kino/detail.html', {
        'kino': kino,
        'orta': orta
    })


from django.db.models import Avg

def top_kino(request):
    kinolar = Kino.objects.annotate(orta=Avg('baholar__qiymat')).order_by('-orta')
    return render(request, 'kino/top.html', {'kinolar': kinolar})