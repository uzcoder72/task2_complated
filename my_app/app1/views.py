from django.shortcuts import render
from django.http import HttpResponse

from app1 import draft
# Create your views here.
def index(request):
    return HttpResponse("My Project in WEB2 bla bla!")

def index_http(request):
    name = "Jackie"
    surname = "Chan"
    nums = [1, 2, 3, 4, 5]
    json_file = draft.read_json("static/cars_api_100_records.json")
    my_dict = {
        'name': name,
        'surname': surname,
        'nums': nums,
        "cars": json_file["data"]
    }
    return render(request, 'index.html', context=my_dict)
def car_info(request, pk):
    json_file = draft.read_json("static/cars_api_100_records.json")
    for x in json_file["data"]:
        car_data = False
        if x["id"] == int(pk):
            car_data = x
            break
    my_dict = {
        'car': car_data
    }
    return render(request, 'car_info.html', context=my_dict)