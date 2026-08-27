from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path("activelisting", views.active_listing, name="activelisting"),
    path("create",views.create_listing,name="create"),
    path("listing/<int:id>",views.listing,name="listing"),
    path("listing/<int:id>/bid/", views.bid, name="bid"),
    path("listing/<int:id>/watch/", views.toggle_watchlist, name="watch"),
    path("watchlist/", views.watchlist, name="watchlist"),
    path("categories/", views.categories, name="categories"),
    path("category/<int:id>/", views.category, name="category"),
    path("listing/<int:id>/close/", views.close_auction, name="close"),
    path("listing/<int:id>/comment/",views.add_comment,name="add_comment"),
]
