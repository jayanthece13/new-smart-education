from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("material/", views.material, name="material"),
    path("quiz/", views.quiz_page, name="quiz"),
    path("progress/", views.progress, name="progress"),
    path("community/", views.community_page, name="community"),
    path("materials/<str:branch>/<int:year>/", views.materials_detail, name="materials_detail"),



    path("get-quiz/", views.get_quiz, name="get_quiz"),
    path("save-result/", views.save_result, name="save_result"),

    
    path("leaderboard/", views.leaderboard, name="leaderboard"),

    path('register/',views.register,name='register'),
    path('login/',views.loginpage,name='login'),
    path('logout/',views.logoutf,name='logout'),
    

    
]
