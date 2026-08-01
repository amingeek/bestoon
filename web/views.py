import datetime

from django.core.serializers.json import DjangoJSONEncoder
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from web.models import Token, Expense, Income, User
@csrf_exempt
def submit_expense(request):

    # TODO: validate post data ( token text amount .. ) validate request should be post

    this_token = request.POST.get('token')
    this_text = request.POST.get('text')
    this_user = User.objects.filter(token__token = this_token).get()
    amount = request.POST.get('amount')
    if 'date' not in request.POST:
        now = datetime.datetime.now()
    else :
        now = datetime.datetime.strptime(request.POST.get('date'),'%Y-%m-%d')
    Expense.objects.create(amount=amount, user=this_user, text=this_text, date = now)
    return JsonResponse({'status': 'ok'})


@csrf_exempt
def submit_income(request):
    # TODO: validate post data ( token text amount .. ) validate request should be post

    this_token = request.POST.get('token')
    this_text = request.POST.get('text')
    this_user = User.objects.filter(token__token=this_token).get()
    amount = request.POST.get('amount')
    if 'date' not in request.POST:
        now = datetime.datetime.now()
    else:
        now = datetime.datetime.strptime(request.POST.get('date'), '%Y-%m-%d')
    Income.objects.create(amount=amount, user=this_user, text=this_text, date=now)
    return JsonResponse({'status': 'ok'})