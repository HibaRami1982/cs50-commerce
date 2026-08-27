from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render,get_object_or_404,redirect
from django.urls import reverse
from decimal import Decimal

from .models import *


def index(request):
    listings=Listing.objects.all()
    return render(request, "auctions/index.html",{
        "listings":listings
    })
def active_listing(request):
    listings=Listing.objects.filter(active=True)
    return render(request, "auctions/activelisting.html",{
        "listings":listings
    })
@login_required
def create_listing(request):
    if request.method=="POST":
        title=request.POST["title"]
        description=request.POST["description"]
        image_url=request.POST.get("image_url")
        starting_bid=request.POST["starting_bid"]
        category_ids=request.POST.getlist("categories")

        listing=Listing.objects.create(
             title=title,
            description=description,
            starting_bid=starting_bid,
            image_url=image_url,
            owner=request.user
        )
        for cat_id in category_ids:
            listing.categories.add(get_object_or_404(Category, id=cat_id))
        return redirect("index")
    return render(request,"auctions/create.html",{
        "categories":Category.objects.all()
    })
def listing(request,id):
    listing=get_object_or_404(Listing,id=id)
    highest_bid = listing.bids.order_by("-amount").first()
    return render(request,"auctions/listing.html",{
        "listing":listing,
        "bids":listing.bids.all(),
        "comments":listing.comments.all(),
        "highest_bid":highest_bid
    })
    
@login_required
def bid(request,id):
    listing=get_object_or_404(Listing,id=id)
    amount=Decimal(request.POST["amount"])
    if amount <= listing.current_price:
        return render(request,"auctions/listing.html",{
            "listing":listing,
            "comments":Comment.objects.all(),
            "bids":Bid.objects.all(),
            "error":"Bid must be higher than current price!"
        })   
    Bid.objects.create(
        listing=listing,
        bidder=request.user,
        amount=amount
    )
    return redirect("listing",id=id)

@login_required
def watchlist(request):
    listings=request.user.watchlist.all()
    return render(request,"auctions/watchlist.html",{
        "listings":listings
    })
@login_required
def toggle_watchlist(request,id):
    listing=get_object_or_404(Listing,pk=id)
    if listing in request.user.watchlist.all():
        request.user.watchlist.remove(listing)
    else:
        request.user.watchlist.add(listing)
    return redirect ("listing",id=id)

def categories(request):
    return render (request,"auctions/categories.html",{
        "categories":Category.objects.all()
    })

def category(request,id):
    category=get_object_or_404(Category, id=id)
    return render (request,"auctions/category.html",{
        "category":category,
        "listings":category.listings.filter(active=True) 
    })
@login_required
def add_comment(request,id):
    listing=get_object_or_404(Listing,id=id)
    if request.method=="POST":
        text=request.POST["comment"]
        Comment.objects.create(
            listing=listing,
            user=request.user,
            text=text
        )
    return redirect("listing",id=id)

@login_required
def close_auction(request,id):
    listing=get_object_or_404(Listing,id=id)
    highest_bid = listing.bids.order_by("-amount").first()
    
    if request.user != listing.owner:
        return redirect("listing",id=id)
    if highest_bid:
        listing.winner = highest_bid.bidder
    listing.active=False
    listing.save()
    return redirect ("listing",id=id)


def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")
