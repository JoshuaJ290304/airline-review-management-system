from django.shortcuts import render
from flightapp import dbconnection
from django.http import HttpResponseRedirect
from django.core.files.storage import FileSystemStorage
from datetime import date
from django.template.defaulttags import register

@register.filter
def custom_range(value):
    return range(value)

@register.filter
def star_rating(value):
    full = int(value/20)
    half = 1 if int((value/10)%2) else 0
    empty = 5-full-half
    return ({'full':full, 'half':half, 'empty':empty})

#Create your views here.
def home(request):
    return render(request,"index.html",{})

def register(request):
    if request.method=="POST":
        n=request.POST.get("name")
        ag=request.POST.get("age")
        con=request.POST.get("contact")
        em=request.POST.get("email")
        ps=request.POST.get("password")
        ph=request.FILES["photo"]
        fs=FileSystemStorage()
        fs.save("flightapp/static/upic/"+ph.name,ph)
        sql="insert into registertb(name,age,contact,email,password,photo)values('"+n+"','"+ag+"','"+con+"','"+em+"','"+ps+"','"+ph.name+"')"
        dbconnection.insertdata(sql)
        sql1="insert into logtb(email,password,utype,status)values('"+em+"','"+ps+"','user','1')"
        dbconnection.insertdata(sql1)
        return HttpResponseRedirect("login?cat=True")
    return render(request,"register.html",{})

def success(request):
    category = request.GET["cat"]
    return render(request, "success.html", {"category": category})

def login(request):
    cat = request.GET.get("cat")
    if request.method=="POST":
        em=request.POST.get('em')
        ps=request.POST.get('ps')
        sql="select * from logtb where email='"+em+"' and password='"+ps+"' and status='1'"
        data=dbconnection.selectdata(sql)
        if data==None:
            return render(request,'login.html',{'msg':'invalid email or password'})
        elif data[3]=="admin":
            request.session['admin']=em
            return HttpResponseRedirect("http://127.0.0.1:8000/adminhome")
        elif data[3]=="user":
            request.session["user"]=em
            return HttpResponseRedirect("http://127.0.0.1:8000/userhome")
        elif data[3]=="agency":
            request.session["agency"]=em
            return HttpResponseRedirect("http://127.0.0.1:8000/agencyhome")
    return render(request,"login.html",{"cat":cat})

def adminhome(request):
    return render(request,"admin/adminhome.html",{})

def addcategory(request):
    if request.method=="POST":
        cat=request.POST.get("cat")
        sql="insert into addcategory(category)values('"+cat+"')"
        dbconnection.insertdata(sql)
        return HttpResponseRedirect("addcat")
    sql="select * from addcategory"
    data=dbconnection.selectalldata(sql)
    return render(request,"admin/addcategory.html",{'d':data})


def admin_del1(request):
    if request.GET.get("del"):
        de=request.GET.get("del")
        qry1="delete from addcategory where id='"+de+"'"
        dbconnection.deldata(qry1)


        return HttpResponseRedirect("http://127.0.0.1:8000/addcat")




def addquestion(request):
    catid=request.GET['id']
    if request.method=="POST":
        ques=request.POST.get("ques")
        sql='insert into addquestion(question,quesid)values("'+ques+'","'+str(catid)+'")'
        dbconnection.insertdata(sql)
        return HttpResponseRedirect("addques?id="+catid)
    sql="select * from addquestion where quesid='"+catid+"'"
    data=dbconnection.selectalldata(sql)
    return render(request,"admin/addquestion.html",{'d':data})

def userhome(request):
    return render(request,"user/userhome.html",{})

def agency(request):
    # import random
    if request.method=="POST":
        n=request.POST.get("name")
        con=request.POST.get("contact")
        em=request.POST.get("email")
        ps=request.POST.get("password")
        ph=request.FILES["photo"]
        fs=FileSystemStorage()
        fs.save("flightapp/static/uagency/"+ph.name,ph)
        sql="insert into addagency(name,contact,email,password,photo,status)values('"+n+"','"+con+"','"+em+"','"+ps+"','"+ph.name+"','0')"
        dbconnection.insertdata(sql)
        sql1="insert into logtb(email,password,utype,status)values('"+em+"','"+ps+"','agency','0')"
        dbconnection.insertdata(sql1)
        return HttpResponseRedirect("login?cat=True")
    return render(request,"addagency.html",{})

def viewagency(request):
    
    sql1="select *from addagency where status='0'"
    data1=dbconnection.selectalldata(sql1)
    print(data1)
    return render(request,'admin/viewagency.html',{'d':data1})

def approve(request):
    ag_id=request.GET["eid"]
    print('daaaaaaa')
    sql1="update logtb set status='1' where email='"+ag_id+"'"
    dbconnection.insertdata(sql1)
    sql2="update addagency set status='1' where email='"+ag_id+"'"
    dbconnection.insertdata(sql2)
    return HttpResponseRedirect("viewagency")

def agencyhome(request):
    return render(request,"agency/agencyhome.html",{})

def rev(request):
    if request.method=="POST":
        ag=request.POST.get("agid")
        return HttpResponseRedirect("review?ag="+ag)
    sql="select * from addagency where status='1'"
    data=dbconnection.selectalldata(sql)
    return render(request,'user/rev.html',{'d':data})

def review(request):
    ag=request.GET['ag']
    if request.method=="POST":
        fl=request.POST.get("flight")
        cid=request.POST.get("cat")
        return HttpResponseRedirect("rew?fl="+str(fl)+"&cid="+str(cid)+"&agid="+str(ag))
    sql="select * from addflight where agency_id='"+ag+"'"
    data=dbconnection.selectalldata(sql)
    sql1="select * from addcategory"
    data1=dbconnection.selectalldata(sql1)
    return render(request,"user/review.html",{'d':data,'d1':data1})

def rew(request):
    fl=request.GET['fl']
    cid=request.GET['cid']
    aid=request.GET['agid']
    em=request.session["user"]
    sql="select * from registertb where email='"+em+"'"
    data=dbconnection.selectdata(sql)
    id=data[0]
    na=data[1]
    if request.method=="POST":
        des=request.POST.get("des")
        mark=0
        d=date.today()
        mark = request.POST["rating"]
        sql='insert into addreview(cusid,cusname,flid,date,mark,description,ag_id)values("'+str(id)+'","'+na+'","'+str(fl)+'","'+str(d)+'","'+str(mark)+'","'+des+'","'+str(aid)+'")'
        dbconnection.insertdata(sql)
        return HttpResponseRedirect('rew?fl='+str(fl)+'&cid='+str(cid)+"&agid="+str(aid))

    qry="SELECT * FROM `addquestion` WHERE quesid='"+cid+"' order by rand() limit 5"
    qst=dbconnection.selectalldata(qry)
    return render(request,'user/rew.html',{'data':qst,'agid':fl})

def addflight(request):
    em=request.session['agency']
    sql="select id from addagency where email='"+em+"'"
    data=dbconnection.selectdata(sql)
    id=data[0]
    if request.method=="POST":
        flname=request.POST.get('flname')
        flid=request.POST.get('flid')
        ca=request.POST.get('ca')
        ph=request.FILES['photo']
        fs=FileSystemStorage()
        fs.save("flightapp/static/uagency/"+ph.name,ph)
        sql="insert into addflight(flight_name,flight_id,capacity,photo,agency_id)values('"+flname+"','"+str(flid)+"','"+ca+"','"+str(ph.name)+"','"+str(id)+"')"
        dbconnection.insertdata(sql)
        return HttpResponseRedirect("addflight")
    sql1="select * from addflight where agency_id='"+str(id)+"'"
    data1=dbconnection.selectalldata(sql1)
    return render(request,"agency/addflight.html",{'d':data1})

def addcrew(request):
    em=request.session['agency']
    fid=request.GET['id']
    sql="select id from addagency where email='"+em+"'"
    data=dbconnection.selectdata(sql)
    qry1="select * from  addcrew where flight_id='"+fid+"'"
    data1=dbconnection.selectalldata(qry1)
    id=data[0]
    if request.method=="POST":
        pi=request.POST.get('pi')
        co=request.POST.get('co')
        air=request.POST.get('air')
        sql="insert into addcrew(pilot,copilot,air_hosters,flight_id,agency_id)values('"+pi+"','"+co+"','"+air+"','"+str(fid)+"','"+str(id)+"')"
        dbconnection.insertdata(sql)
        return HttpResponseRedirect("addflight")



    return render(request,"agency/addcrew.html",{'data1':data1})

def viewreview(request):
    em=request.session["agency"]
    qry="select id from addagency where email='"+em+"'"
    aid=dbconnection.selectdata(qry)[0]
    sql="SELECT addreview.cusname,addreview.date,addreview.mark,addreview.description,addreview.flid,registertb.contact,registertb.email,addflight.flight_name,addagency.name,registertb.id,addreview.id FROM  `addreview` INNER JOIN registertb ON addreview.cusid=registertb.id INNER JOIN addflight ON addflight.id=addreview.flid INNER JOIN addagency ON addreview.ag_id=addagency.id WHERE addreview.ag_id='"+str(aid)+"'"
    data=dbconnection.selectalldata(sql)
    print(data)
    return render(request,"agency/viewreview.html",{'data':data})

def viewrev(request):
    sql="SELECT addreview.cusname,addreview.date,addreview.mark,addreview.description,addreview.flid,registertb.contact,registertb.email,addflight.flight_name,addagency.name,registertb.id,addreview.id FROM  `addreview` INNER JOIN registertb ON addreview.cusid=registertb.id INNER JOIN addflight ON addflight.id=addreview.flid INNER JOIN addagency ON addreview.ag_id=addagency.id where addreview.st=0"
    data=dbconnection.selectalldata(sql)
    qry = "select * from addagency"
    agencies = dbconnection.selectalldata(qry)
    return render(request,"admin/viewrev.html",{'data':data, 'agencies': agencies})

def delques(request):
    did=request.GET['did']
    id=request.GET['id']
    sql="delete from addquestion where id='"+did+"'"
    dbconnection.deldata(sql)
    return HttpResponseRedirect("addques?id="+str(id))

def reply(request):
    rid=request.GET['rid']
    uid=request.GET['uid']
    if request.method=='POST':
        rep=request.POST.get('rep')
        qry="UPDATE `addreview` SET `st`=st+1 WHERE id='"+rid+"'"
        dbconnection.insertdata(qry)
        qry1="insert into reply(rep,uid,rid,aid)value('"+rep+"','"+uid+"','"+rid+"','admin')"
        dbconnection.insertdata(qry1)
        return HttpResponseRedirect('viewreviews')
    return render(request,'admin/reply.html') 

def forward(request):
    rid = request.GET["rid"]
    uid = request.GET["uid"]
    qry = f"update addreview set st = '1' where id = '{rid}'"
    dbconnection.insertdata(qry)
    return HttpResponseRedirect("viewreviews")
   
def reply_a(request):
    em=request.session["agency"]
    rid=request.GET['rid']
    uid=request.GET['uid']
    if request.method=='POST':
        rep=request.POST.get('rep')
        qry="UPDATE `addreview` SET `st1`=st+1 WHERE id='"+rid+"'"
        dbconnection.insertdata(qry)
        qry1="insert into reply(rep,uid,rid,aid)value('"+rep+"','"+uid+"','"+rid+"','"+em+"')"
        dbconnection.insertdata(qry1)
        return HttpResponseRedirect('viewreview')
    return render(request,'agency/reply_a.html')  
def mrev(request):
    em=request.session["user"]
    sql="select id from registertb where email='"+em+"'"
    cid=dbconnection.selectdata(sql)
    qry="SELECT addreview.date,addreview.description,addreview.mark,addflight.photo,addagency.name,addreview.id FROM `addreview` INNER JOIN addflight on addreview.flid=addflight.id INNER JOIN addagency on addreview.ag_id=addagency.id where addreview.cusid='"+str(cid[0])+"'"
    data=dbconnection.selectalldata(qry)
    return render(request,'user/mrev.html',{'data':data})
def v_det(request):
    id=request.GET['id']
    em=request.session["user"]

    # agency reply
    qry="SELECT reply.rep,reply.aid,addagency.photo,addagency.name FROM `reply` INNER JOIN addreview on reply.rid=addreview.id INNER JOIN addagency on reply.aid=addagency.email WHERE rid='"+str(id)+"'"
    data=dbconnection.selectdata(qry)

    # review details
    sq="select mark,description,date from addreview where id='"+id+"'"
    rev=dbconnection.selectdata(sq)

    #admin reply
    qry1="select * from reply where aid='admin' and rid='"+id+"'"
    data1=dbconnection.selectdata(qry1)

    #user photo
    qry2="select photo from registertb where email='"+em+"'"
    ph=dbconnection.selectdata(qry2)
    
    return render(request,'user/v_det.html',{'data':data,'data1':data1,'photo':ph[0],'rev':rev})


def agency_review(request):
    agency = request.POST["agency"]
    utype=request.GET["utype"]
    sql=f"SELECT addreview.cusname,addreview.date,addreview.mark,addreview.description,addreview.flid,registertb.contact,registertb.email,addflight.flight_name,addagency.name,registertb.id,addreview.id FROM  `addreview` INNER JOIN registertb ON addreview.cusid=registertb.id INNER JOIN addflight ON addflight.id=addreview.flid INNER JOIN addagency ON addreview.ag_id=addagency.id where addreview.ag_id={agency}"
    reviews = dbconnection.selectalldata(sql)
    return render(request, "agencyreview.html", {"reviews": reviews, "utype": utype})

def select_agency(request):
    sql="select * from addagency where status"
    data=dbconnection.selectalldata(sql)
    return render(request, "user/selectagency.html", {'d':data})