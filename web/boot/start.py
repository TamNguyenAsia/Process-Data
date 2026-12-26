"""What the web page runs first (index.html). Python and the libraries get ready while the visitor is still typing the ID; the app arrives after the login and goes on from here.
On a computer (run.bat) app/app.py runs directly and this file is not used."""
import gate

await gate.wait()          # noqa: F704  (stlite lets a script wait)
exec(gate.code(), globals())
