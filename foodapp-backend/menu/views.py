from rest_framework import viewsets
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from .models import MenuItem
from .serializers import MenuItemSerializer
from api.views import CsrfExemptSessionAuthentication

class MenuItemViewSet(viewsets.ModelViewSet):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    authentication_classes = [CsrfExemptSessionAuthentication]

    def get_queryset(self):
        queryset = super().get_queryset()
        restaurant_id = self.request.query_params.get('restaurant')
        owner_id = self.request.query_params.get('owner')

        # Logic to decide if we show unapproved items
        show_all = False
        
        if self.request.user.is_authenticated:
            # Check if user is staff (Admin)
            if self.request.user.is_staff:
                show_all = True
            
            # Check if user is owner of the specific restaurant being requested
            elif restaurant_id:
                from restaurants.models import Restaurant
                try:
                    restaurant = Restaurant.objects.get(id=restaurant_id)
                    if hasattr(self.request.user, 'userprofile') and restaurant.owner == self.request.user.userprofile:
                        show_all = True
                except Restaurant.DoesNotExist:
                    pass
            # Check if user is the owner being filtered by
            elif owner_id:
                if hasattr(self.request.user, 'userprofile') and str(self.request.user.userprofile.id) == str(owner_id):
                    show_all = True

        if not show_all:
            queryset = queryset.filter(is_approved=True)

        search_query = self.request.query_params.get('search')
        if search_query:
            from django.db.models import Q
            queryset = queryset.filter(Q(name__icontains=search_query) | Q(description__icontains=search_query))

        if restaurant_id:
            queryset = queryset.filter(restaurant_id=restaurant_id)
        if owner_id:
            queryset = queryset.filter(restaurant__owner_id=owner_id)
            
        return queryset

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)
