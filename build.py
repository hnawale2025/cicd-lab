import os
from datetime import datetime
from app import add, subtract, multiply, divide

os.makedirs("site", exist_ok=True)
build_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

html = f"""<!DOCTYPE html>
<html>
<head><title>CI/CD Lab</title></head>
<body style="font-family: Arial; margin: 40px;">
  <h1>Calculator App - Deployed by CI/CD Pipeline</h1>
  <p>2 + 3 = {add(2, 3)}</p>
  <p>10 - 4 = {subtract(10, 4)}</p>
  <p>3 x 4 = {multiply(3, 4)}</p>
  <p>10 / 2 = {divide(10, 2)}</p>
  <p><b>Build time:</b> {build_time}</p>
</body>
</html>"""

with open("site/index.html", "w") as f:
    f.write(html)

print("Build successful: site/index.html created")