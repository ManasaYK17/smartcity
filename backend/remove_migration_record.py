import sqlite3
conn=sqlite3.connect('db.sqlite3')
c=conn.cursor()
print('Before:', c.execute("SELECT id, app, name FROM django_migrations WHERE app='accounts'").fetchall())
c.execute("DELETE FROM django_migrations WHERE app='accounts' AND name='0002_user_department_user_police_station'")
conn.commit()
print('After:', c.execute("SELECT id, app, name FROM django_migrations WHERE app='accounts'").fetchall())
conn.close()
