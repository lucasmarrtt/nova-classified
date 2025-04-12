from django.http import Http404
from django.contrib.auth.mixins import UserPassesTestMixin

class AnonymousRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return not self.request.user.is_authenticated

    def handle_no_permission(self):
        raise Http404("Página não encontrada.")  # Levanta erro 404