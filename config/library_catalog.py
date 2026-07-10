LIBRARY_ORDER = [
    "cryptography",
    "pycryptodome",
    "openssl",
    "pynacl",
]

LIBRARY_CATALOG = {
    "cryptography": {
        "display_name": "cryptography",
        "algorithms": [
            {
                "name": "AES-256-CBC",
                "category": "Simetric",
                "operations": "encrypt / decrypt",
            },
            {
                "name": "RSA-2048 OAEP-SHA256",
                "category": "Asimetric",
                "operations": "encrypt / decrypt",
            },
            {
                "name": "SHA-256",
                "category": "Hashing",
                "operations": "hash",
            },
        ],
        "analysis": [
            "Din testele efectuate se observă că această bibliotecă este una dintre cele mai echilibrate din proiect. Ea este importantă nu doar prin valorile obținute în benchmark, ci și prin faptul că a fost suficient de clară și stabilă pentru a fi folosită și în partea practică a aplicației.",
            "Un aspect important este integrarea directă în Python, fără apeluri externe sau soluții ocolitoare. Din acest motiv, rezultatele obținute pentru această bibliotecă spun destul de bine atât ceva despre performanță, cât și despre ușurința de utilizare într-o aplicație reală.",
            "În ansamblu, cryptography leagă foarte bine partea de analiză experimentală de partea practică a proiectului, motiv pentru care poate fi privită ca una dintre bibliotecile de bază ale aplicației."
        ],
        "strengths": [
            "Se integrează direct și natural în codul Python.",
            "Poate fi folosită atât pentru benchmark, cât și pentru operații reale pe mesaje și fișiere.",
            "Are o implementare clară și ușor de urmărit în aplicație.",
        ],
    },

    "pycryptodome": {
        "display_name": "PyCryptodome",
        "algorithms": [
            {
                "name": "AES-256-CBC",
                "category": "Simetric",
                "operations": "encrypt / decrypt",
            },
            {
                "name": "RSA-2048 OAEP-SHA256",
                "category": "Asimetric",
                "operations": "encrypt / decrypt",
            },
            {
                "name": "SHA-256",
                "category": "Hashing",
                "operations": "hash",
            },
        ],
        "analysis": [
            "În proiect, PyCryptodome s-a dovedit utilă pentru implementări directe și ușor de urmărit ale algoritmilor testați. Din acest motiv, este o bibliotecă potrivită pentru partea de benchmark și pentru analiza mai multor implementări clasice.",
            "Un avantaj important este faptul că wrapper-ele construite peste această bibliotecă sunt clare și relativ ușor de înțeles. Asta ajută mult atunci când vrei să urmărești exact ce se întâmplă în timpul testelor și să păstrezi o structură coerentă în cod.",
            "În cadrul proiectului, PyCryptodome este valoroasă mai ales prin simplitatea cu care poate fi folosită în benchmark și prin faptul că oferă o bază bună pentru comparația internă dintre implementările clasice incluse în aplicație."
        ],
        "strengths": [
            "Permite implementări directe și clare în Python.",
            "Se potrivește bine în structura modulară a aplicației.",
            "Este utilă pentru testarea și evaluarea unor algoritmi clasici.",
        ],
    },

    "openssl": {
        "display_name": "OpenSSL",
        "algorithms": [
            {
                "name": "AES-256-CBC",
                "category": "Simetric",
                "operations": "encrypt / decrypt",
            },
            {
                "name": "RSA-2048 OAEP-SHA256",
                "category": "Asimetric",
                "operations": "encrypt / decrypt",
            },
            {
                "name": "SHA-256",
                "category": "Hashing",
                "operations": "hash",
            },
        ],
        "analysis": [
            "În cazul OpenSSL, analiza nu se rezumă doar la algoritmii folosiți, ci și la modul de integrare în aplicație. Pentru că această soluție este apelată extern, rezultatele reflectă și costul practic al acestei integrări.",
            "Acest lucru face ca OpenSSL să fie foarte interesant în proiect, deoarece oferă o perspectivă mai apropiată de utilizarea unor instrumente consacrate în practică, nu doar a unor biblioteci integrate direct în codul Python.",
            "În ansamblu, OpenSSL adaugă valoare lucrării prin faptul că arată cum se comportă o soluție externă importantă atunci când este inclusă în același cadru de analiză cu celelalte biblioteci."
        ],
        "strengths": [
            "Este un instrument consacrat și larg folosit în practică.",
            "Extinde analiza dincolo de bibliotecile Python integrate direct.",
            "Permite includerea în proiect a unei perspective mai apropiate de utilizarea reală.",
        ],
        "important_note": (
            "La OpenSSL, rezultatele trebuie citite și prin prisma modului de integrare. "
            "Poziția sa în clasament nu reflectă doar algoritmul folosit, ci și costul apelurilor "
            "externe realizate din aplicația Python."
        ),
    },

    "pynacl": {
        "display_name": "PyNaCl",
        "algorithms": [
            {
                "name": "XChaCha20-Poly1305",
                "category": "Simetric",
                "operations": "encrypt / decrypt",
            },
            {
                "name": "Curve25519 Box",
                "category": "Asimetric",
                "operations": "encrypt / decrypt",
            },
            {
                "name": "BLAKE2b",
                "category": "Hashing",
                "operations": "hash",
            },
        ],
        "analysis": [
            "PyNaCl completează bine analiza din proiect prin faptul că introduce o abordare modernă a criptografiei, diferită de implementările clasice bazate pe AES, RSA și SHA-256.",
            "Prin includerea acestei biblioteci, aplicația nu se limitează doar la implementări clasice, ci oferă și o perspectivă mai actuală asupra modului în care pot fi folosite primitivele criptografice.",
            "În cadrul proiectului, PyNaCl este valoroasă mai ales pentru diversitatea tehnică pe care o aduce în analiză și pentru faptul că lărgește plaja de implementări evaluate."
        ],
        "strengths": [
            "Introduce în proiect algoritmi și primitive moderne.",
            "Lărgește perspectiva analizei dincolo de implementările clasice.",
            "Este utilă pentru o imagine mai completă asupra bibliotecilor incluse în aplicație.",
        ],
        "important_note": (
            "PyNaCl completează analiza prin folosirea unor algoritmi moderni, diferiți de cei "
            "clasici utilizați în celelalte implementări."
        ),
    },
}