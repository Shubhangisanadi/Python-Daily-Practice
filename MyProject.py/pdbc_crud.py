import mysql.connector

class customerdb_info:

  con=mysql.connector.connect(
    host="localhost",
    username="root",
    password="root",
    database="customer_info"
)

  def insertdata(self):
      cur =  self.con.cursor()
      cur.execute("insert into customer(cust_ID,cust_name,email,city)values(%s,%s,%s,%s)",(112,'ramesh','ramesh@gamil.com','nsk'))
      self.con.commit()
      print("inserted ... !")


  def deletdata(self):
      cur = self.con.cursor()
      cur.execute("delete from customer where cust_ID =%s",(111,))
      self.con.commit()
      print("deleted...!")
      

  def updatedata(self):
      cur = self.con.cursor()
      cur.execute("update customer set city =%s where cust_ID=%s", ('Mumbai',112))
      self.con.commit()
      print("updated...!")

  def getAIData(self):
      cur = self.con.cursor()
      cur.execute("select * from customer")
      record = cur.fetchall()

      for r in record:
          print(r)

  def getSingleData(self):
      cur = self.con.cursor()
      cur.execute("select * from customer where cust_ID= %s",(112,))
      data = cur.fetchone()
      print(data)
      cur.close()
      self.con.close()
      
      

cus = customerdb_info()
cus.insertdata()
cus.deletdata()
cus.updatedata()
cus.getAIData()
cus.getSingleData()


  