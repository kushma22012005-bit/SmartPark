from django.urls import path
from . import views

urlpatterns = [
    path("", views.login_view, name="login"),

    path("setup-account/", views.temporary_create_account, name="setup_account"),

    path("dashboard/", views.dashboard, name="dashboard"),

    path("api/dashboard/", views.dashboard_api, name="dashboard_api"),

    path("parking-map/", views.slots_view, name="slots"),

    path("entry/", views.entry_view, name="entry"),

    path("exit/", views.exit_view, name="exit"),

    path("records/", views.records_view, name="records"),

    path("logout/", views.logout_view, name="logout"),
]