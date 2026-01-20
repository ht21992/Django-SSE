# events/views.py
import time
import json
from django.http import StreamingHttpResponse
from django.utils.timezone import now

def event_stream():
    while True:
        data = {
            "message": "Server time update",
            "time": now().isoformat(),
        }

        yield f"data: {json.dumps(data)}\n\n"
        time.sleep(2)


def sse_view(request):
    response = StreamingHttpResponse(
        event_stream(),
        content_type='text/event-stream'
    )
    response['Cache-Control'] = 'no-cache'
    response['X-Accel-Buffering'] = 'no'  # important for nginx
    return response