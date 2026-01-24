from django.core.exceptions import PermissionDenied
from django.core.exceptions import PermissionDenied

class UserIsOwnerMixin:
    def dispatch(self, request, *args, **kwargs):
        instance = self.get_object()

        if instance.get_owner() != request.user:
            raise PermissionDenied

        return super().dispatch(request, *args, **kwargs)

