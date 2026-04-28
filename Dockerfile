# alap image kiválasztása
FROM python:3.10-slim

# munkakönyvtár beállítása
WORKDIR /app

# szükséges csomagok telepítése
RUN apt-get update && apt-get install -y \
    build-essential \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# függőségek telepítése a requirements.txt alapján
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# forráskód másolása a konténerbe
COPY . .

# port megnyitása a Flask alkalmazásnak
EXPOSE 5000

# program indítása
CMD ["flask", "run", "--host=0.0.0.0"]