from rest_framework.generics import ListCreateAPIView, get_object_or_404, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated

from .serializers import *
from .models import *

class IncomeListCreateAPIView(ListCreateAPIView):
    permission_classes = [IsAuthenticated]

    queryset = Transit.objects.all()
    serializer_class = TransitSerializer

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user, type="Income")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user, type="Income")

class ExpenseListCreateAPIView(ListCreateAPIView):
    permission_classes = [IsAuthenticated]

    queryset = Transit.objects.all()
    serializer_class = TransitSerializer

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user, type="Expense")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user, type="Expense")

class IncomeRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]

    queryset = Transit.objects.all()
    serializer_class = TransitSerializer

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user, type="Income")

    def perform_update(self, serializer):
        serializer.save(user=self.request.user, type="Income")

    def perform_destroy(self, instance):
        if instance.user == self.request.user and instance.type == "Income":
            instance.delete()


class ExpenseRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]

    queryset = Transit.objects.all()
    serializer_class = TransitSerializer

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user, type="Expense")

    def perform_update(self, serializer):
        serializer.save(user=self.request.user, type="Expense")

    def perform_destroy(self, instance):
        if instance.user == self.request.user and instance.type == "Expense":
            instance.delete()