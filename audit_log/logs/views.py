from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import ItemSerializer
from django.contrib.auth import authenticate, login
from django.contrib.contenttypes.models import ContentType
from auditlog.models import LogEntry
from django.utils.decorators import method_decorator
import json
from .models import Item
from django.views.decorators.csrf import csrf_exempt


@method_decorator(csrf_exempt, name='dispatch')
class LoginView(APIView):

    authentication_classes = [] 
    permission_classes = []     

    def post(self, request):

       
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(username=username, password=password)
        if not user:
            return Response({"error": "Invalid credentials"}, status=400)

        login(request, user)

        LogEntry.objects.create(
            actor=user,
            action=LogEntry.Action.ACCESS,
            content_type=ContentType.objects.get_for_model(user),
            object_pk=str(user.pk),
            changes=json.dumps(
            {
                "action": "LOGIN",
                "username": user.username,
            })
        )

        return Response(
        {
            "message": "Login successful",
            "username": user.username,
            "role": "admin" if user.is_staff else "user"
        })


class ActivityLogs(APIView):

    def get(self, request):
        logs = LogEntry.objects.all().order_by("-timestamp")
        data = [
            {
                "actor": str(log.actor),
                "object": log.object_repr,
                "changes": log.changes,
                "time": log.timestamp
            } 
            for log in logs
        ]
        return Response(data)

class ItemListView(APIView):
    def get(self, request):
        items = Item.objects.all()
        serializer = ItemSerializer(items, many=True)
        return Response(serializer.data)