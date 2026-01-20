from django.urls import path
from .views import sse_view

urlpatterns = [
    path("stream/", sse_view, name="sse_stream"),
]
