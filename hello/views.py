from django.shortcuts import render

def hello_view(request):
    return render(request, 'hello/hello.html')

def next_view(request):
    return render(request, 'hello/next.html')  # ← これを忘れていたら追加！
