from django.urls import path
from flightapp import views

urlpatterns=[
    path('',views.home),
    path('home',views.home),
    path('login',views.login),
    path('adminhome',views.adminhome),
    path('addcat',views.addcategory),
    path('addques',views.addquestion),
    path('register',views.register),
    path('userhome',views.userhome),
    path('agency',views.agency),
    path('viewagency',views.viewagency),
    path('approve',views.approve),
    path('agencyhome',views.agencyhome),
    path('review',views.review),
    path('rew',views.rew),
    path('rev',views.rev),
    path('addflight',views.addflight),
    path('addcrew',views.addcrew),
    path('logout',views.login),
    path('viewreview',views.viewreview),
    path('viewreviews',views.viewrev),
    path('delques',views.delques),
    path('reply',views.reply),
    path('reply_a',views.reply_a),
    path('mrev',views.mrev),
    path('v_det',views.v_det),
    path('success',views.success),
    path('agency_review',views.agency_review),
    path('select_agency',views.select_agency),
    path('forward',views.forward),


    path('admin_del1',views.admin_del1),
]