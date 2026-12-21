from django.http import JsonResponse
from .models import tarefas

def lista_tarefas(request):
    jogos = list(Jogo.objects.values())
    return JsonResponse(jogos, safe=False)

def jogos_jogando(request):
    jogos = list(Jogo.objects.filter(status='JG').values())
    return JsonResponse(jogos, safe=False)