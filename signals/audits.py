from django.db.models.signals import pre_save, post_save, pre_delete
from django.dispatch import receiver
from django.forms.models import model_to_dict
from django.contrib.auth.models import AnonymousUser
from api.models.audits import AuditsLogs

import threading
_thread_locals = threading.local()

def get_current_user():
    return getattr(_thread_locals, 'user', None)


class CurrentUserMiddleware:
    """Middleware para armazenar o usuário atual em thread local."""
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        _thread_locals.user = request.user
        response = self.get_response(request)
        return response


# ============================================================
# PRE SAVE
# ============================================================
@receiver(pre_save)
def audit_pre_save(sender, instance, **kwargs):

    # Ignora logs e ignora tudo fora do app "api"
    if sender.__name__ == "AuditsLogs" or sender._meta.app_label != "api":
        return

    try:
        old = sender.objects.get(pk=instance.pk)
        instance._old_data = model_to_dict(old)
    except sender.DoesNotExist:
        instance._old_data = None


# ============================================================
# POST SAVE
# ============================================================
@receiver(post_save)
def audit_post_save(sender, instance, created, **kwargs):

    # Ignora logs e ignora tudo fora do app "api"
    if sender.__name__ == "AuditsLogs" or sender._meta.app_label != "api":
        return

    user = get_current_user()
    user = None if isinstance(user, AnonymousUser) else user

    old_data = getattr(instance, '_old_data', None)
    new_data = model_to_dict(instance)

    if created:
        changes = new_data
        action = 'create'
    else:
        changes = {
            field: {"old": old_data[field], "new": new_data[field]}
            for field in new_data
            if old_data and old_data.get(field) != new_data[field]
        }
        if not changes:
            return
        action = 'update'

    AuditsLogs.objects.create(
        user=user,
        action=action,
        model=sender.__name__,
        object_id=str(instance.pk),
        changes=changes
    )


# ============================================================
# PRE DELETE
# ============================================================
@receiver(pre_delete)
def audit_pre_delete(sender, instance, **kwargs):

    # Ignora logs e ignora tudo fora do app "api"
    if sender.__name__ == "AuditsLogs" or sender._meta.app_label != "api":
        return

    user = get_current_user()
    user = None if isinstance(user, AnonymousUser) else user

    AuditsLogs.objects.create(
        user=user,
        action='delete',
        model=sender.__name__,
        object_id=str(instance.pk),
        changes=model_to_dict(instance)
    )
