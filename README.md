# Crypto Benchmark

Proiect de diplomă — aplicație web pentru analiza și evaluarea performanțelor unor biblioteci criptografice open-source.

---

## Despre proiect

Aplicația oferă un cadru comun pentru testarea mai multor biblioteci și implementări criptografice. Sunt evaluate operații de criptare simetrică, criptare asimetrică și hashing, iar rezultatele sunt salvate într-o bază de date MySQL și afișate printr-o interfață web realizată cu Flask.

Scopul proiectului nu este stabilirea unei ierarhii absolute între biblioteci, deoarece acestea nu oferă întotdeauna aceleași primitive și nu sunt integrate în același mod. Aplicația urmărește analiza comportamentului lor în condiții similare de testare.

---

## Tehnologii utilizate

**Backend și interfață web:** Python, Flask, HTML, CSS  
**Bază de date:** MySQL  
**Măsurarea performanței:** `time.perf_counter()`, `psutil`  
**Biblioteci criptografice:** cryptography, PyCryptodome, PyNaCl  
**Instrument extern:** OpenSSL, apelat prin `subprocess`

---

## Biblioteci și operații evaluate

### cryptography
- AES-256-CBC
- RSA-2048 OAEP-SHA256
- SHA-256

### PyCryptodome
- AES-256-CBC
- RSA-2048 OAEP-SHA256
- SHA-256

### PyNaCl
- XChaCha20-Poly1305
- Curve25519-Box
- BLAKE2b

### OpenSSL
- AES-256-CBC
- RSA-2048 OAEP-SHA256
- SHA-256

---

## Funcționalități

**Benchmark criptografic**
- Selectarea unei dimensiuni de fișier sau rularea tuturor fișierelor disponibile
- Selectarea numărului de repetări
- Etapă de warm-up înaintea măsurătorilor
- Rotația deterministă a ordinii bibliotecilor
- Verificarea corectitudinii operațiilor de criptare și decriptare
- Salvarea fiecărei rulări în baza de date

**Fișiere de test**
- 1 MB
- 4 MB
- 16 MB
- 32 MB
- 64 MB
- 128 MB

**Metrici**
- Timp de execuție
- Memorie suplimentară utilizată
- Throughput

**Vizualizarea rezultatelor**
- Rezultate medii
- Grafice
- Clasament
- Stabilitatea rezultatelor
- Filtrare după bibliotecă, algoritm, operație și dimensiunea fișierului

**Funcționalități practice**
- Criptarea și decriptarea mesajelor cu AES-256-CBC
- Generarea și utilizarea cheilor în format Base64
- Criptarea hibridă a fișierelor folosind AES și RSA
- Generarea fișierului criptat, a cheii AES criptate și a cheii private RSA
- Validarea cheilor și a datelor introduse

---

## Structura proiectului

```text
crypto_benchmark/
├── app.py
├── main.py
├── config/
├── database/
├── data/
│   └── input/
├── src/
│   ├── benchmarking/
│   ├── benchmarks/
│   ├── crypto_services/
│   └── wrappers/
├── static/
├── templates/
└── web_helpers/
```

---

## Cerințe

Pentru rularea proiectului sunt necesare:

- Python 3.12
- MySQL
- OpenSSL instalat și disponibil în `PATH`
- Bibliotecile Python din `requirements.txt`

Verificarea OpenSSL:

```powershell
openssl version
```

---

## Configurarea bazei de date

1. Pornește serverul MySQL.
2. Deschide fișierul:

```text
database/schema.sql
```

3. Execută scriptul în HeidiSQL, MySQL Workbench sau alt client MySQL.
4. Configurează conexiunea prin variabilele de mediu:

```powershell
$env:DB_HOST="localhost"
$env:DB_USER="root"
$env:DB_PASSWORD="parola_ta"
$env:DB_NAME="crypto_benchmark"
```

Dacă OpenSSL nu este disponibil direct prin comanda `openssl`, poate fi configurată calea executabilului:

```powershell
$env:OPENSSL_BIN="C:\cale\catre\openssl.exe"
```

---

## Cum rulezi proiectul local

Creează și activează mediul virtual:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Instalează dependențele:

```powershell
pip install -r requirements.txt
```

Pornește aplicația Flask:

```powershell
py app.py
```

Aplicația va fi disponibilă la:

```text
http://127.0.0.1:5000
```

---

## Rulare directă fără interfața web

Fișierul `main.py` rulează un experiment pentru toate fișierele de test, cu 5 repetări:

```powershell
py main.py
```

---

## Observații metodologice

- Rezultatele depind de sistemul de operare, procesor, memorie, versiunile bibliotecilor și procesele active.
- OpenSSL este apelat ca proces extern, ceea ce introduce un cost suplimentar de inițializare.
- Memoria este monitorizată pentru procesul Python și procesele copil.
- Operațiile asimetrice folosesc un payload de 32 bytes și sunt analizate separat de operațiile pe fișiere.
- Benchmark-ul măsoară performanța implementărilor și a modului lor de integrare, nu securitatea matematică a algoritmilor.
