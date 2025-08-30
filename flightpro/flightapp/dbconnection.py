import pymysql
db=pymysql.connect(host="localhost",user="root",password="",database="projectdb")

def selectdata(qry):
    cur=db.cursor()
    cur.execute(qry)
    data=cur.fetchone()
    return data

def insertdata(qry):
    cur=db.cursor()
    cur.execute(qry)
    db.commit()

def selectalldata(qry):
    cur=db.cursor()
    cur.execute(qry)
    data=cur.fetchall()
    return data

def deldata(qry):
    cur=db.cursor()
    cur.execute(qry)
    db.commit()