from models.students import student
from config.database import init_db

class StudentDao:

  def get_all(self):
    return Student.query.all()

  def get_by_id(self,s_id):
    return Student.query.get(s_id)

  def save_student(self, student):
    db.session.add(student)
    db.session.commit
  
  def update(self, student):
    db.session.comit()
    return student

  def delete(self, student):
    db.session.delete(student)
    db.session.commit()