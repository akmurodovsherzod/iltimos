from django.urls import path
from .views import CarListApiView,CarCreateApiView,CarEditApiView,CarDeleteApiView

from django.urls import path
from .views import (

    TelephoneDetailDelete,
    TelephoneCreate,
    TelephoneUpdate,
    TelephoneList,
    TelephoneMixed
)

urlpatterns = [
    path("detail-delete/<int:pk>/", TelephoneDetailDelete.as_view()),
    path("create/", TelephoneCreate.as_view()),
    path("update/<int:pk>/", TelephoneUpdate.as_view()),
    path("list/", TelephoneList.as_view()),
    path("mixed/", TelephoneMixed.as_view()),
]










