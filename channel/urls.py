from django.urls import path
from. import views
urlpatterns = [
    path("",views.signup_view,name="signup_view"),
    path("loginpage/",views.loginpage,name="loginpage"),
    path("dashboardpage/",views.dashboardpage,name="dashboard"),
    path("meeting/",views.videocall,name="meeting"),
    path("logout/",views.logout_view,name="logout"),
    path("JoinRoom/",views.joinroom_view,name="joinRoom"),


  
]
