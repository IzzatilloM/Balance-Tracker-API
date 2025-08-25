from rest_framework.generics import CreateAPIView, get_object_or_404, RetrieveAPIView
from rest_framework.permissions import IsAuthenticated

from .serializers import *
from .models import *

class RegisterAPIView(CreateAPIView):
    # permission_classes = (IsAuthenticated, )
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

class UserRetrieveAPIView(RetrieveAPIView):
    permission_classes = [IsAuthenticated]
    queryset = User.objects.all()
    serializer_class = UserDetailsSerializer

    def get_object(self):
        return self.request.user