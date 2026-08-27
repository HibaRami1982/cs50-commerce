from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone


class User(AbstractUser):
   watchlist = models.ManyToManyField(
        "Listing",
        blank=True,
        related_name="watched_by"
        )

#define category
class Category(models.Model):
    name=models.CharField(max_length=64)
    def __str__(self):
        return self.name
    
#define Listing
class Listing(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField()
    image_url=models.URLField(blank=True)
    starting_bid=models.DecimalField(max_digits=10,decimal_places=2)
    active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)

    owner=models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="listings"
    )

    categories=models.ManyToManyField(
        Category,
        blank=True,
        related_name="listings"

    )
    winner = models.ForeignKey(
    User,
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name="won_auctions"
)

    def __str__(self):
        return self.title
    
    @property
    def current_price(self):
        highest_bid= self.bids.order_by("-amount").first()
        if highest_bid:
            return highest_bid.amount
        return self.starting_bid
    #@property
    #def winner(self):
       # highest_bid = self.bids.order_by("-amount").first()

        #if highest_bid:
          #  return highest_bid.bidder

        #return None
    
    
        


#define Bid
class Bid(models.Model):
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    created_at=models.DateTimeField(auto_now_add=True)

    listing=models.ForeignKey(
        Listing,
        on_delete=models.CASCADE,
        related_name="bids"
    )
    bidder=models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="bids"

    )

#define comment
class Comment(models.Model):
    text=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)

    user=models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="comments"
    )

    listing=models.ForeignKey(
        Listing,
        on_delete=models.CASCADE,
        related_name="comments"
    )
    
    @property
    def time_since(self):
        now = timezone.now()
        diff = now - self.created_at

        seconds = diff.total_seconds()

        if seconds < 10:
            return f"just now"
        elif seconds < 60:
            
            return f"{int(seconds)}s"
        elif seconds < 3600:
            minutes = int(seconds // 60)
            return f"{minutes}m"
        elif seconds < 86400:
            hours = int(seconds // 3600)
            return f"{hours}h"
        else:
            days = int(seconds // 86400)
            return f"{days}d"

