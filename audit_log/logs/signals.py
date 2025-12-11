# signals.py
from django.contrib.auth.signals import user_logged_in
from django.dispatch import receiver
from auditlog.models import LogEntry
from django.contrib.contenttypes.models import ContentType
from django.contrib.auth.models import User
import json

@receiver(user_logged_in)
def log_user_login(sender, request, user, **kwargs):    
    user_content_type = ContentType.objects.get_for_model(User)
    
    LogEntry.objects.create(
        actor=user,
        action=LogEntry.Action.ACCESS,
        content_type=user_content_type,
        object_pk=str(user.pk),
        changes=json.dumps({
            'action_type': 'LOGIN',
            'username': user.username,
            'user_id': user.id,
            'message': 'User logged in successfully'
        })
    )