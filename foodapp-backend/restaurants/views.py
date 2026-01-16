from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from .models import Restaurant, Category
from .serializers import RestaurantSerializer, CategorySerializer
from api.views import CsrfExemptSessionAuthentication

class RestaurantViewSet(viewsets.ModelViewSet):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer
    lookup_field = 'slug'
    authentication_classes = [CsrfExemptSessionAuthentication]

    def get_object(self):
        lookup_url_kwarg = self.lookup_url_kwarg or self.lookup_field
        lookup_value = self.kwargs.get(lookup_url_kwarg)

        # Try to lookup by ID if value is a valid integer
        if lookup_value and lookup_value.isdigit():
            queryset = self.filter_queryset(self.get_queryset())
            from django.shortcuts import get_object_or_404
            obj = get_object_or_404(queryset, pk=lookup_value)
            self.check_object_permissions(self.request, obj)
            return obj
            
        return super().get_object()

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

from .models import Review, Booking
from .serializers import ReviewSerializer, BookingSerializer
from django.core.mail import send_mail
from django.conf import settings

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    authentication_classes = [CsrfExemptSessionAuthentication]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        restaurant_id = self.request.query_params.get('restaurant')
        if restaurant_id:
            queryset = queryset.filter(restaurant_id=restaurant_id)
        return queryset

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    authentication_classes = [CsrfExemptSessionAuthentication] 
    permission_classes = []

    def get_queryset(self):
        queryset = super().get_queryset()
        email = self.request.query_params.get('email')
        
        if email:
            queryset = queryset.filter(email=email)
        elif self.request.user.is_authenticated:
            queryset = queryset.filter(email=self.request.user.email)
            
        return queryset.order_by('-created_at')

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

    def perform_create(self, serializer):
        booking = serializer.save()
        # Send confirmation email
        try:
            send_mail(
                'Table Booking Confirmation - TasteLocal',
                f'Dear {booking.customer_name},\n\nYour table booking at {booking.restaurant.name} for {booking.guests} guests on {booking.date} at {booking.time} has been received.\n\nThank you for choosing us!',
                settings.DEFAULT_FROM_EMAIL,
                [booking.email],
                fail_silently=False,
            )
            print(f"Booking confirmation sent to {booking.email}")
        except Exception as e:
            print(f"Failed to send booking email: {e}")

    @action(detail=True, methods=['post', 'patch'])
    def cancel(self, request, pk=None):
        booking = self.get_object()
        if booking.status in ['Pending', 'Confirmed']:
            booking.status = 'Cancelled'
            booking.save()
            return Response({'message': 'Booking cancelled successfully'})
        return Response({'error': f'Booking with status {booking.status} cannot be cancelled'}, status=status.HTTP_400_BAD_REQUEST)

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)
