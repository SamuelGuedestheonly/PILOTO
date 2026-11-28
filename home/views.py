from django.shortcuts import render


def index(request):
    return render(request, 'index.html')


def sobre(request):
    return render(request, 'sobre.html')


def contato(request):
    return render(request, 'contato.html')


# Exercício 1: Parâmetro string (usuario)
def perfil(request, usuario):
    return render(request, 'perfil.html', {'usuario': usuario})


# Exercício 2: Parâmetro inteiro (1 a 7 -> dia da semana)
def diasemana(request, dia):
    dias = {
        1: 'Domingo',
        2: 'Segunda-feira',
        3: 'Terça-feira',
        4: 'Quarta-feira',
        5: 'Quinta-feira',
        6: 'Sexta-feira',
        7: 'Sábado',
    }
    nome_dia = dias.get(dia, 'Dia inválido')
    return render(request, 'diasemana.html', {'nome_dia': nome_dia})