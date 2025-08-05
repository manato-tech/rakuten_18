from django.urls import path
from .views import hello_view, next_view  # ← ここで next_view を追加

urlpatterns = [
    path('hello/', hello_view),
    path('next/', next_view),  # ← 新しいページのルート
]
