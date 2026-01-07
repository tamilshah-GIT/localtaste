from rest_framework import viewsets
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from .models import Restaurant, Category
from .serializers import RestaurantSerializer, CategorySerializer

class RestaurantViewSet(viewsets.ModelViewSet):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        owner_id = self.request.query_params.get('owner')
        
        # If looking for specific owner's restaurants
        if owner_id:
            queryset = queryset.filter(owner_id=owner_id)
        # If logged in user is viewing a specific restaurant (retrieve) or list
        elif self.request.user.is_authenticated:
             # Allow seeing own restaurants regardless of approval
             # But if listing all, we might want to still filter? 
             # For now, let's keep it simple: if you are auth, you can see your own restaurants.
             # AND approved ones from others.
             # BUT simpler: just check if user is owner of the restaurant.
             # This is hard to filter in queryset without Q objects.
             from django.db.models import Q
             # Show if approved OR if current user is owner
             queryset = queryset.filter(Q(is_approved=True) | Q(owner__user=self.request.user))
        else:
            queryset = queryset.filter(is_approved=True)
        return queryset

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

    def perform_create(self, serializer):
        if hasattr(self.request.user, 'userprofile'):
            serializer.save(owner=self.request.user.userprofile)
        else:
            serializer.save()

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)
