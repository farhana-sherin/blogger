
from django.urls import path
from web.views import index
from web.views import login
from web.views import register
from web.views import create
from web.views import blog

from web.views import account
from web.views import logout
from web.views import delete
from web.views import edit


app_name="web"

urlpatterns = [
   path('',index,name="index"),
   path('login/',login,name="login"),
   path('register/',register,name="register"),
   path('create/',create,name="create"),
   path('blog/<int:id>/',blog,name="blog"),
   
   path('account/',account,name="account"),
   path('logout/',logout,name="logout"),
   path('delete/<int:id>/',delete,name="delete"),
   path('edit/<int:id>/',edit,name="edit"),

   
  
]


