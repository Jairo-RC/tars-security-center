"""Prueba aislada con la función record de TARS V1.7.3 y datos ficticios."""
import ipaddress
import sqlite3
import time

db = sqlite3.connect(":memory:")
now = 1800000000  # Reloj fijo para que la salida sea reproducible.

def init(db):
    db.executescript("""
    CREATE TABLE IF NOT EXISTS kv(k TEXT PRIMARY KEY,v TEXT);
    CREATE TABLE IF NOT EXISTS events(id TEXT PRIMARY KEY,t INTEGER,ip TEXT,src TEXT,rule TEXT,sev INTEGER);
    CREATE INDEX IF NOT EXISTS byip ON events(ip,t);
    CREATE INDEX IF NOT EXISTS bytime ON events(t);
    CREATE TABLE IF NOT EXISTS incidents(t INTEGER,ip TEXT,reason TEXT);
    CREATE INDEX IF NOT EXISTS recent ON incidents(ip,reason,t);
    CREATE TABLE IF NOT EXISTS queue(msg TEXT);
    """)
def get(k):
    row=db.execute('SELECT v FROM kv WHERE k=?',(k,)).fetchone()
    return row[0] if row else None
def put(k,v):
    db.execute('INSERT OR REPLACE INTO kv VALUES (?,?)',(k,v))
def queue(msg):
    db.execute('INSERT INTO queue VALUES (?)',(msg,))
def record(key,t,ip,src,rule,sev):
    ip=str(ipaddress.ip_address(ip))
    t=int(t)
    if t>now+120 or t<now-7*86400:return
    if not db.execute('INSERT OR IGNORE INTO events VALUES(?,?,?,?,?,?)',(key,t,ip,src,rule,sev)).rowcount:return
    if t<now-3600:return
    other=db.execute('SELECT DISTINCT src FROM events WHERE ip=? AND t BETWEEN ? AND ? AND src!=?',(ip,t-300,t+300,src)).fetchall()
    reasons=[]
    if src=='IDS' and sev==1:reasons.append('Prioridad 1 SID '+rule)
    for (peer,) in other:reasons.append('Coincidencia '+' + '.join(sorted([src,peer])))
    for reason in reasons:
        if db.execute('SELECT 1 FROM incidents WHERE ip=? AND reason=? AND t>?',(ip,reason,now-1800)).fetchone():continue
        db.execute('INSERT INTO incidents VALUES(?,?,?)',(now,ip,reason))
        queue(reason+' · revisar localmente '+time.strftime('%H:%M',time.localtime(t)))

init(db)
ip = "192.0.2.10"  # Dirección reservada para documentación.
record("a", now-500, ip, "IDS", "demo", 3)
record("b", now-200, ip, "CS", "demo", 2)  # Límite de 300 s.
record("b", now-200, ip, "CS", "demo", 2)  # Identificador repetido.
record("c", now-199, ip, "CS", "demo", 2)  # Fuera de ventana.
record("d", now-180, "192.0.2.11", "IDS", "demo", 1)
record("e", now-170, "192.0.2.11", "IDS", "demo", 1)  # Mismo motivo.
record("f", now-160, "192.0.2.12", "F2B", "demo", 2)

assert db.execute("SELECT count(*) FROM events").fetchone()[0] == 6
reasons = db.execute("SELECT reason FROM incidents ORDER BY rowid").fetchall()
assert reasons == [("Coincidencia CS + IDS",), ("Prioridad 1 SID demo",)]
assert db.execute("SELECT count(*) FROM queue").fetchone()[0] == 2
print("6 eventos únicos | 1 coincidencia | 1 aviso P1 agrupado | 2 en cola")
db.close()
