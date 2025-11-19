import random
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Ticket, Draw
from .forms import ManualTicketForm


def home(request):
    latest_draw = Draw.objects.order_by('-round').first()
    return render(request, 'lotto/home.html', {'latest_draw': latest_draw})



def buy_ticket(request):
    if request.method == 'POST':
        mode = request.POST.get('mode')  # 'auto' or 'manual'

        if mode == 'auto':
            nums = random.sample(range(1, 46), 6)
            ticket = Ticket.objects.create(
                user=request.user,
                n1=nums[0], n2=nums[1], n3=nums[2],
                n4=nums[3], n5=nums[4], n6=nums[5],
                is_auto=True
            )
            messages.success(request, f"자동 번호로 티켓이 발급되었습니다: {nums}")
            return redirect('lotto:my_tickets')

        else:
            form = ManualTicketForm(request.POST)
            if form.is_valid():
                cd = form.cleaned_data
                ticket = Ticket.objects.create(
                    user=request.user,
                    n1=cd['n1'], n2=cd['n2'], n3=cd['n3'],
                    n4=cd['n4'], n5=cd['n5'], n6=cd['n6'],
                    is_auto=False
                )
                messages.success(request, "수동 번호로 티켓이 발급되었습니다.")
                return redirect('lotto:my_tickets')
    else:
        form = ManualTicketForm()

    return render(request, 'lotto/buy_ticket.html', {'form': form})


def my_tickets(request):
    tickets = Ticket.objects.filter(user=request.user).order_by('-buy_time')
    latest_draw = Draw.objects.order_by('-round').first()

    # 최신 회차 기준으로 match_count 계산
    if latest_draw:
        winning = set(latest_draw.winning_numbers())
        for t in tickets:
            if t.draw == latest_draw:
                # 이미 계산된 것만 두고
                continue
            # 회차 연결 및 매치 계산
            t.draw = latest_draw
            matches = len(set(t.numbers()) & winning)
            t.match_count = matches
            t.save()

    return render(request, 'lotto/my_tickets.html', {'tickets': tickets, 'latest_draw': latest_draw})



def is_staff(user):
    return user.is_staff


@user_passes_test(is_staff)
def create_draw(request):
    if request.method == 'POST':
        nums = random.sample(range(1, 46), 6)
        draw = Draw.objects.create(
            n1=nums[0], n2=nums[1], n3=nums[2],
            n4=nums[3], n5=nums[4], n6=nums[5],
        )
        # 해당 회차 기준 모든 티켓 match_count 갱신
        winning = set(draw.winning_numbers())
        tickets = Ticket.objects.filter(draw__isnull=True)
        for t in tickets:
            t.draw = draw
            t.match_count = len(set(t.numbers()) & winning)
            t.save()

        messages.success(request, f"{draw.round}회차 추첨 완료! 당첨 번호: {nums}")
        return redirect('lotto:draw_result', round=draw.round)

    return render(request, 'lotto/create_draw.html')


@user_passes_test(is_staff)
def draw_result(request, round):
    draw = get_object_or_404(Draw, round=round)
    tickets = Ticket.objects.filter(draw=draw).order_by('-match_count')
    return render(request, 'lotto/draw_result.html', {'draw': draw, 'tickets': tickets})


@user_passes_test(is_staff)
def sales_report(request):
    draws = Draw.objects.all().order_by('-round')
    data = []
    for d in draws:
        tks = Ticket.objects.filter(draw=d)
        data.append({
            'draw': d,
            'count': tks.count(),
        })
    return render(request, 'lotto/sales_report.html', {'data': data})
