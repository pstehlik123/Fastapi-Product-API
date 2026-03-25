# Web-Framework Vergleich: Node.js, Angular, React, Django und FastAPI

**Unterrichtsskript für moderne Webentwicklung**

**Autor:** Albert Schwingenschlögl  
**Datum:** Februar 2026  
**Zielgruppe:** Fortgeschrittene Studierende mit Programmierkenntnissen

---

## Executive Summary

Dieses Skript bietet eine umfassende Analyse moderner Web-Frameworks mit Fokus auf Node.js, Angular, React, Django und FastAPI. Besonderes Augenmerk liegt auf der Kombination React (Frontend) mit FastAPI (Backend) als empfohlener Stack für moderne Webanwendungen. Das Skript behandelt theoretische Konzepte wie OOP und API-Design sowie praktische Implementierungen mit Installationsanleitungen für alle gängigen Betriebssysteme.

---

## 1. Einführung in moderne Web-Architektur

### 1.1 Die Drei-Schichten-Architektur

Moderne Webanwendungen folgen typischerweise einer klaren Trennung zwischen Frontend, Backend und Datenbank. Diese Architektur ermöglicht:

- Klare Verantwortlichkeiten und Separation of Concerns
- Unabhängige Entwicklung und Deployment der Komponenten
- Skalierbarkeit durch horizontale und vertikale Erweiterung
- Technologieunabhängigkeit zwischen den Schichten

**Architekturübersicht:**

![Moderne Web-Architektur mit Frontend, Backend und Datenbank](/home/albert/Downloads/generated-image.png)

*Abbildung 1: Moderne Web-Architektur mit Frontend, Backend und Datenbank*

### 1.2 Frontend vs. Backend - Aufgaben und Verantwortlichkeiten

**Frontend (Client-Side):**

Das Frontend ist die Präsentationsschicht, die im Browser des Benutzers ausgeführt wird[1].

- Darstellung der Benutzeroberfläche (UI)
- Verarbeitung von Benutzereingaben
- Lokale Validierung und State Management
- Kommunikation mit Backend über HTTP/HTTPS
- Rendering und Performance-Optimierung

**Backend (Server-Side):**

Das Backend ist die Logikschicht, die auf dem Server ausgeführt wird[1].

- Geschäftslogik und Datenverarbeitung
- Authentifizierung und Autorisierung
- Datenbankoperationen (CRUD)
- API-Endpunkte bereitstellen
- Sicherheit und Datenschutz gewährleisten

### 1.3 APIs als Kommunikationsschnittstelle

**Was ist eine API?**

Eine API (Application Programming Interface) definiert die Regeln und Protokolle, nach denen verschiedene Softwarekomponenten miteinander kommunizieren[2].

**REST-API Prinzipien:**

1. **Stateless:** Jede Anfrage enthält alle notwendigen Informationen
2. **Client-Server:** Klare Trennung zwischen Client und Server
3. **Cacheable:** Antworten können gecacht werden
4. **Uniform Interface:** Einheitliche Schnittstelle über HTTP-Methoden
5. **Layered System:** Mehrschichtige Architektur möglich

**HTTP-Methoden:**

| Methode | Verwendung               | Beispiel       |
| ------- | ------------------------ | -------------- |
| GET     | Daten abrufen            | /api/users/123 |
| POST    | Neue Ressource erstellen | /api/users     |
| PUT     | Ressource aktualisieren  | /api/users/123 |
| DELETE  | Ressource löschen        | /api/users/123 |
| PATCH   | Teil-Update              | /api/users/123 |

*Tabelle 1: REST API HTTP-Methoden*

---

---

### Die Architektur von RESTful APIs: Fundamente und Prinzipien nach Roy Fielding

Der Begriff REST (Representational State Transfer) ist heute allgegenwärtig, wird jedoch häufig missverstanden oder als bloßes Synonym für HTTP-basierte APIs verwendet. Um die wahre Tiefe dieses Architekturstils zu erfassen, ist ein Blick in die Geschichte und die theoretische Herleitung unerlässlich.

Im Jahr 2000 veröffentlichte Roy Fielding seine wegweisende Doktorarbeit "Architectural Styles and the Design of Network-based Software Architectures" an der University of California. Fielding war nicht nur ein akademischer Forscher, sondern tief in der Standardisierung des World Wide Web verwurzelt; er war einer der Hauptautoren der HTTP/1.0- und HTTP/1.1-Spezifikationen sowie Mitbegründer des Apache-HTTP-Server-Projekts. Sein Ziel war es, die architektonischen Prinzipien zu identifizieren, die das Web so erfolgreich, skalierbar und resilient gemacht hatten. REST ist das Ergebnis dieser Analyse – ein Hybridstil, der aus verschiedenen netzwerkbasierten Architekturstilen abgeleitet wurde.

### Die sechs zentralen Randbedingungen (Constraints)

Fielding definierte REST über eine Reihe von Randbedingungen. Nur wenn ein System alle zwingenden Bedingungen erfüllt, darf es als "RESTful" bezeichnet werden.

##### 1. Client-Server-Architektur:

Diese Bedingung erzwingt eine klare Trennung der Belange. Der Client kümmert sich um die Benutzeroberfläche und den Benutzerkontext, während der Server die Datenspeicherung und Geschäftslogik übernimmt. Diese Trennung ermöglicht es, dass sich beide Seiten unabhängig voneinander entwickeln können.

##### 2. Zustandslosigkeit (Statelessness):

Jede Anfrage vom Client an den Server muss alle notwendigen Informationen enthalten, um die Anfrage zu verstehen und zu bearbeiten. Der Server speichert keinen Sitzungskontext zwischen den Anfragen. Dies verbessert die Sichtbarkeit für Überwachungsmechanismen, die Zuverlässigkeit bei Netzwerkfehlern und vor allem die Skalierbarkeit, da der Server keine Ressourcen für die Verwaltung von Sitzungszuständen vorhalten muss.

##### 3. Cachebarkeit:

Um die Netzwerkeffizienz zu optimieren, müssen Antworten explizit als cachebar oder nicht-cachebar gekennzeichnet werden. Dies ermöglicht es Clients oder zwischengeschalteten Komponenten (Proxies), Antworten wiederzuverwenden und so die Latenz zu verringern.

##### 4. Einheitliche Schnittstelle (Uniform Interface):

Dies ist die komplexeste und wichtigste Bedingung. Sie unterteilt sich in vier Unteraspekte:
        ◦ Identifikation von Ressourcen: Jede Ressource wird über eine eindeutige Kennung (URI) adressiert.
        ◦ Manipulation von Ressourcen durch Repräsentationen: Der Client manipuliert eine Ressource nicht direkt, sondern sendet oder empfängt eine Repräsentation (z.B. JSON, XML oder HTML).
        ◦ Selbstbeschreibende Nachrichten: Jede Nachricht enthält genügend Metadaten (z.B. MIME-Types), um zu beschreiben, wie die Information zu verarbeiten ist.
        ◦ HATEOAS (Hypermedia as the Engine of Application State): Dies ist das am häufigsten ignorierte Prinzip. Ein Client sollte den Zustand der Anwendung ausschließlich durch Hyperlinks steuern, die vom Server in den Repräsentationen bereitgestellt werden.

##### 5. Mehrschichtiges System (Layered System):

Die Architektur erlaubt es, dass zwischen Client und Server verschiedene Schichten (z.B. Load Balancer, Firewalls, Caches) existieren, ohne dass der Client davon wissen muss.21 Dies fördert die Sicherheit und Skalierbarkeit.

##### 6. Code on Demand (Optional):

Server können die Funktionalität eines Clients erweitern, indem sie ausführbaren Code (z.B. JavaScript-Skripte) übertragen.

![](/home/albert/.var/app/com.github.marktext.marktext/config/marktext/images/2026-02-27-16-19-25-image.png)

##### Pädagogische Erklärung: Was bedeutet "Representational State Transfer"?

Der Name selbst ist oft eine Quelle der Verwirrung. Pädagogisch lässt er sich wie folgt erklären: Eine Webanwendung kann als eine Zustandsmaschine betrachtet werden.Der Benutzer navigiert durch die Anwendung, indem er von einem Zustand in den nächsten wechselt. 

Anstatt jedoch, dass der Server diesen Zustand für den Benutzer verwaltet (was die Skalierbarkeit einschränken würde), wird der Zustand der Ressource in einer Repräsentation (wie einem JSON-Dokument) über das Netzwerk transferiert.Wenn Sie beispielsweise eine Liste von Produkten ansehen, erhalten Sie die Repräsentation des Zustands "Produktkatalog". Wenn Sie auf ein Produkt klicken, transferiert der Server die Repräsentation des Zustands "Produktdetails" an Sie.

##### Aufbau und Mechanismen: URIs, Methoden und Statuscodes

In einem REST-System sind Ressourcen die zentralen Einheiten. Eine Ressource ist eine konzeptionelle Abbildung auf eine Menge von Entitäten. Beispielsweise ist "die heutige Wettervorhersage" eine Ressource, auch wenn sich der konkrete Inhalt täglich ändert. Diese Ressourcen werden über URIs (Uniform Resource Identifiers) angesprochen. Ein wesentlicher Unterschied zu älteren RPC-Ansätzen ist, dass URIs Substantive (Ressourcen) und keine Verben (Aktionen) darstellen sollten.

Die Aktionen werden durch standardisierte HTTP-Verben definiert:
    • GET: Ruft eine Repräsentation ab (sicher und idempotent).
    • POST: Erzeugt eine neue untergeordnete Ressource.
    • PUT: Ersetzt eine Ressource vollständig.
    • PATCH: Aktualisiert eine Ressource teilweise.
    • DELETE: Entfernt eine Ressource.

Die Kommunikation wird durch numerische Statuscodes ergänzt, die den Erfolg oder die Art des Fehlers signalisieren:
    • 200 OK / 201 Created: Erfolg.
    • 400 Bad Request: Client-Fehler in der Anfrage.
    • 404 Not Found: Ressource existiert nicht.
    • 500 Internal Server Error: Server-seitiges Problem.

##### Historische Ablösung von SOAP

Bevor REST zum De-facto-Standard wurde, war SOAP (Simple Object Access Protocol) vorherrschend. SOAP ist ein strenges Protokoll, das auf XML basiert und oft als "aufgebläht" und komplex empfunden wurde. Während SOAP eigene Standards für Sicherheit und Transaktionen definierte (WS-* Spezifikationen), nutzt REST die bereits vorhandenen Mechanismen von HTTP. Die Simplexität von REST und die bessere Eignung für mobile Endgeräte führten dazu, dass es SOAP in den meisten öffentlichen Web-APIs verdrängte. Heute wird SOAP primär noch in Legacy-Systemen oder spezifischen Enterprise-Umgebungen eingesetzt, die formale Verträge zwischen Diensten benötigen.

## 2. Framework-Vergleich - Backend-Technologien

Die Entscheidung für ein Web-Framework determiniert maßgeblich die Geschwindigkeit der Feature-Entwicklung und die langfristigen Betriebskosten. Während Frameworks wie Angular und React den Frontend-Bereich dominieren, bieten Node.js, Django und FastAPI unterschiedliche Ansätze für die serverseitige Logik. Ein fundiertes Verständnis dieser Unterschiede ist für Softwarearchitekten unerlässlich.

### 2.1 Node.js (mit Express/NestJS)

![](/home/albert/.var/app/com.github.marktext.marktext/config/marktext/images/2026-02-27-16-36-21-image.png)

**Überblick:**

Node.js ist eine JavaScript-Runtime-Umgebung, die auf der V8-Engine von Chrome basiert und JavaScript auf dem Server ausführt[3].

**Charakteristika:**

- **Sprache:** JavaScript/TypeScript
- **Paradigma:** Event-driven, non-blocking I/O
- **Architektur:** Single-threaded mit Event Loop
- **Paketmanager:** npm (größtes Ökosystem mit über 1 Million Paketen)

**Vorteile:**

- JavaScript auf Frontend und Backend (Full-Stack JavaScript)
- Exzellente Performance für I/O-intensive Operationen
- 40-60% bessere Concurrent Connection Handling als Python-basierte Lösungen[4]
- Ideal für Real-Time Applications (WebSockets, Chat, Streaming)
- Riesiges Ökosystem durch npm
- Niedrige Einstiegshürde für JavaScript-Entwickler

**Nachteile:**

- Schwächer bei CPU-intensiven Berechnungen
- Callback Hell bei schlechtem Code-Design (durch async/await gemildert)
- Weniger strukturiert als opinionated Frameworks
- Komplexeres Debugging bei asynchronen Operationen

**Performance-Daten:**

Node.js erreicht etwa 44.000 Requests pro Sekunde in Benchmark-Tests[5] und ist besonders stark bei concurrent I/O Operationen.

**Best Use Cases:**

- Real-Time Anwendungen (Chat, Live-Updates, Gaming)
- API Gateways und Microservices
- Streaming-Dienste (Video, Audio)
- Full-Stack JavaScript Projekte
- Serverless Functions (AWS Lambda, Cloud Functions)

### 2.2 Django (Python)

![](/home/albert/.var/app/com.github.marktext.marktext/config/marktext/images/2026-02-27-16-39-47-image.png)

**Überblick:**

Django ist ein "batteries-included" Full-Stack Web-Framework für Python, das seit 2005 entwickelt wird und auf dem MVC-Pattern (Model-View-Controller) basiert[6].

**Charakteristika:**

- **Sprache:** Python 3.8+
- **Philosophie:** "Batteries included" - alles integriert
- **Architektur:** MTV (Model-Template-View)
- **ORM:** Django ORM (integriert)

**Vorteile:**

- Umfangreiches Built-in Tooling (Admin-Panel, ORM, Auth, Forms)
- Ausgereifte Sicherheitsfeatures (CSRF, XSS, SQL Injection Protection)
- Strukturierter und konsistenter Code durch Konventionen
- Exzellente Dokumentation
- Große Community und Langzeitstabilität
- Ideal für datenintensive Anwendungen

**Nachteile:**

- Monolithische Architektur kann für reine APIs zu umfangreich sein
- Langsamere Performance bei hoher Concurrent Load
- WSGI-Standard ist synchron (ASGI verfügbar, aber weniger performant)
- Längere Lernkurve durch viele Konzepte
- Weniger flexibel als Microframeworks

**Performance-Daten:**

Django erreicht etwa 4.000 RPS (WSGI) bzw. 1.600 RPS (ASGI) in Standard-Konfiguration[7]. Bei async Endpoints verbessert sich die Performance deutlich.

**Best Use Cases:**

- Content Management Systeme
- E-Commerce Plattformen
- Datenintensive Enterprise-Anwendungen
- Anwendungen mit komplexen Admin-Anforderungen
- Projekte mit strengen Security-Requirements

### 2.3 FastAPI (Python)

![](/home/albert/.var/app/com.github.marktext.marktext/config/marktext/images/2026-02-27-16-40-58-image.png)

**Überblick:**

FastAPI ist ein modernes, hochperformantes Python-Framework für API-Entwicklung, das 2018 veröffentlicht wurde und auf Starlette und Pydantic basiert[8].

**Charakteristika:**

- **Sprache:** Python 3.8+ (mit Type Hints)
- **Architektur:** ASGI-basiert (asynchron)
- **Philosophie:** API-first, automatische Dokumentation
- **Validation:** Pydantic Models

**Vorteile:**

- Automatische OpenAPI/Swagger Dokumentation (out-of-the-box)
- Native Type-Safety durch Python Type Hints
- Herausragende async Performance (25.000-35.000 RPS)[4]
- Minimaler Boilerplate-Code
- Automatische Validierung durch Pydantic
- Native Integration mit Python Data Science Ecosystem
- Ideal für AI/ML APIs
- Moderne Python-Features (async/await)

**Nachteile:**

- Jüngeres Framework mit kleinerer Community als Django
- Weniger Built-in Features (bewusst minimalistisch)
- Externe Packages für Admin-Panel, Auth etc. notwendig
- Bei datenbank-intensiven Operationen teilweise langsamer als erwartet

**Performance-Daten:**

FastAPI erreicht 25.000-35.000 RPS standardmäßig und bis zu 4.400+ RPS mit optimierter Konfiguration (asyncpg, multiple workers, ujson)[4]. Bei I/O-bound Operations (z.B. Datenbank-Zugriffe) übertrifft FastAPI sowohl Django als auch Node.js[7].

**Best Use Cases:**

- REST APIs und Microservices
- AI/ML Model Serving (PyTorch, TensorFlow, scikit-learn)
- Data Processing APIs
- Datenbank-intensive CRUD Operationen
- API-first Development
- Integration mit Python Data Science Stack

### 2.4 Backend Framework Vergleichstabelle

| Kriterium         | Node.js       | Django       | FastAPI       |
| ----------------- | ------------- | ------------ | ------------- |
| Sprache           | JavaScript/TS | Python       | Python        |
| Lernkurve         | Mittel        | Steil        | Flach         |
| Performance (RPS) | 44.000        | 4.000        | 25.000-35.000 |
| Async Support     | Nativ         | ASGI (addon) | Nativ         |
| Type Safety       | TypeScript    | Type Hints   | Type Hints    |
| Built-in Features | Minimal       | Umfangreich  | Minimal       |
| API Dokumentation | Manuell       | Manuell      | Automatisch   |
| Real-Time         | Exzellent     | Gut          | Gut           |
| AI/ML Integration | Bridges nötig | Gut          | Exzellent     |
| Community         | Sehr groß     | Groß         | Wachsend      |

*Tabelle 2: Backend Framework Vergleich*

### 2.5 Framework-Wahl Entscheidungsmatrix

![](/home/albert/.var/app/com.github.marktext.marktext/config/marktext/images/2026-02-28-18-37-12-image.png)

**Wähle Node.js wenn:**

- Full-Stack JavaScript gewünscht
- Real-Time Features (Chat, Live-Updates, Streaming)
- Hohe Concurrent Connections erforderlich
- Microservices mit geringem Overhead
- Bestehendes JavaScript-Team

**Wähle Django wenn:**

- Full-Stack Web-Anwendung mit Frontend
- Umfangreiches Admin-Panel benötigt
- Etablierte Best Practices und Konventionen gewünscht
- Enterprise-Anwendung mit Langzeitstabilität
- Integrierte Security-Features essentiell

**Wähle FastAPI wenn:**

- Moderne API-first Architektur
- AI/ML Model Integration
- Automatische API-Dokumentation gewünscht
- Python Data Science Ecosystem notwendig
- Maximale Performance bei API-Operationen
- Type Safety ohne Overhead

---

## 3. Framework-Vergleich - Frontend-Technologien

### 3.1 React

**Überblick:**

React ist eine JavaScript-Bibliothek für den Bau von Benutzeroberflächen, entwickelt von Facebook (Meta) seit 2013[9].

![](/home/albert/.var/app/com.github.marktext.marktext/config/marktext/images/2026-02-28-18-40-51-image.png)

**Charakteristika:**

- **Typ:** UI-Bibliothek (keine vollständiges Framework)
- **Sprache:** JavaScript/TypeScript
- **Paradigma:** Komponentenbasiert, deklarativ
- **Rendering:** Virtual DOM

**Vorteile:**

- Flachere Lernkurve als Angular
- Große Flexibilität bei Tool-Wahl
- Virtual DOM für effiziente Updates
- Riesige Community (203K GitHub Stars)[10]
- Umfangreiches Ökosystem an Bibliotheken
- React Native für Mobile Development
- One-way Data Flow (einfacher zu debuggen)
- Hooks für moderne Funktionale Komponenten

**Nachteile:**

- Viele Entscheidungen notwendig (Routing, State Management)
- Kann Anfänger mit zu vielen Optionen überfordern
- Benötigt externe Libraries für Full-Stack Features
- Weniger opinionated (kann zu inkonsistentem Code führen)

**Marktdaten:**

React wird von etwa 44.7% der Entwickler verwendet und erscheint in rund 75% der Frontend-Job-Anzeigen[11]. Die Kombination React + TypeScript + Node.js Backend ist der am häufigsten nachgefragte Full-Stack.

**Best Use Cases:**

- Single Page Applications (SPAs)
- Dynamische User Interfaces mit häufigen Updates
- Social Media Platforms (Facebook, Instagram, Netflix nutzen React)
- Startups mit schnellem MVP-Requirement
- Projekte mit hoher UI-Interaktivität

### 3.2 Angular

**Überblick:**

Angular ist ein vollständiges Frontend-Framework, entwickelt von Google seit 2016 (Angular 2+)[12].

![](/home/albert/.var/app/com.github.marktext.marktext/config/marktext/images/2026-02-28-18-44-33-image.png)

**Charakteristika:**

- **Typ:** Full-Featured Framework
- **Sprache:** TypeScript (verpflichtend)
- **Architektur:** MVC (Model-View-Controller)
- **Rendering:** Real DOM mit Ivy Renderer

**Vorteile:**

- Alles integriert (Routing, HTTP, Forms, Testing)
- TypeScript-first für starke Type Safety
- Klare Struktur und Konventionen
- Two-Way Data Binding
- Dependency Injection System
- Umfangreiche CLI für Automatisierung
- Google-Support mit Langzeitstabilität
- Ideal für Enterprise-Anwendungen

**Nachteile:**

- Steilere Lernkurve
- Größere Bundle Size (~500KB+ vs. React ~100KB)[13]
- Mehr Boilerplate-Code
- Two-Way Binding kann bei großen Apps Performance-Probleme verursachen
- Breaking Changes bei Major Versions

**Marktdaten:**

Angular hat 86.7K GitHub Stars[13] und ist besonders stark im Enterprise-Bereich vertreten (Gmail, YouTube, PayPal nutzen Angular).

**Best Use Cases:**

- Enterprise-Anwendungen mit komplexer Logik
- Große Teams mit Bedarf an strikten Konventionen
- Datenintensive Anwendungen mit vielen Forms
- Langfristige Projekte mit Wartbarkeit als Priorität
- Anwendungen mit umfangreichen Admin-Panels

### 3.3 Frontend Framework Vergleichstabelle

| Kriterium        | React                     | Angular                   |
| ---------------- | ------------------------- | ------------------------- |
| Typ              | UI-Bibliothek             | Full Framework            |
| Sprache          | JS/TS (optional)          | TypeScript                |
| Lernkurve        | Flacher                   | Steiler                   |
| Bundle Size      | ~100KB                    | ~500KB+                   |
| Data Binding     | One-Way                   | Two-Way                   |
| Routing          | External (React Router)   | Built-in                  |
| State Management | External (Redux, Context) | Built-in (Services, NgRx) |
| Mobile           | React Native              | Ionic                     |
| Testing          | External (Jest)           | Built-in (Karma/Jasmine)  |
| Community        | 203K Stars                | 86.7K Stars               |
| Job Market       | Sehr hoch                 | Hoch (Enterprise)         |
| Performance      | Virtual DOM               | Real DOM + Ivy            |

*Tabelle 3: Frontend Framework Vergleich*

### 3.4 Frontend-Wahl Entscheidungsmatrix

![](/home/albert/.var/app/com.github.marktext.marktext/config/marktext/images/2026-02-28-18-47-30-image.png)

**Wähle React wenn:**

- Flexibilität und Freiheit bei Tool-Wahl gewünscht
- Schnelle MVP-Entwicklung erforderlich
- Dynamische UIs mit häufigen Updates
- Startup oder kleineres Projekt
- Team bevorzugt weniger strikte Strukturen
- Mobile App mit React Native geplant

**Wähle Angular wenn:**

- Enterprise-Anwendung mit strikter Struktur
- Großes Team mit Bedarf an Konsistenz
- Umfangreiche Forms und Data-Heavy UI
- Langfristige Wartbarkeit Priorität
- TypeScript von Anfang an gewünscht
- Built-in Tooling bevorzugt

---

## 4. Objektorientierte Programmierung (OOP) in Web-Frameworks

### 4.1 OOP-Grundkonzepte

Objektorientierte Programmierung ist ein Programmierparadigma, das auf dem Konzept von "Objekten" basiert, die Daten und Code enthalten.

**Die vier Säulen der OOP:**

1. **Encapsulation (Kapselung):** Daten und Methoden werden in Objekten gekapselt
2. **Abstraction (Abstraktion):** Komplexe Implementierungen werden hinter einfachen Interfaces versteckt
3. **Inheritance (Vererbung):** Klassen können Eigenschaften von anderen Klassen erben
4. **Polymorphism (Polymorphie):** Objekte können verschiedene Formen annehmen

### 4.2 OOP in Python (Django und FastAPI)

**Python-Klassen Grundlagen:**

```python
class User:
    """Benutzer-Klasse mit OOP-Konzepten"""

    # Klassen-Variable (shared)
    user_count = 0

    def __init__(self, username, email):
        # Instanz-Variablen (unique per object)
        self.username = username
        self.email = email
        User.user_count += 1

    def greet(self):
        """Instanz-Methode"""
        return f"Hallo, ich bin {self.username}"

    @classmethod
    def get_user_count(cls):
        """Klassen-Methode"""
        return cls.user_count

    @staticmethod
    def validate_email(email):
        """Statische Methode"""
        return "@" in email
```

**OOP in Django:**

Django verwendet OOP extensiv für Models, Views und Forms:

```python
from django.db import models
from django.views import View

# Model-Klasse (ORM)
class Product(models.Model):
    """Product Model mit Inheritance"""
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def get_discounted_price(self, discount_percent):
        """Business Logic in Model"""
        return self.price * (1 - discount_percent / 100)

# View-Klasse (Class-Based View)
class ProductListView(View):
    """Klassen-basierte View mit HTTP-Methoden"""

    def get(self, request):
        products = Product.objects.all()
        return render(request, 'products.html', {'products': products})

    def post(self, request):
        # Handle product creation
        pass
```

**OOP in FastAPI:**

<details>
  <summary>Detaillierte Erklärung des FastAPI‑Codes</summary>

## 1. Imports und App-Instanz

```python
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, validator
from typing import Optional
from datetime import datetime

app = FastAPI()
```

- `FastAPI`: Klasse, mit der die eigentliche Web‑API‑Applikation erzeugt wird. `app = FastAPI()` erstellt das zentrale **Application‑Objekt**, an das alle Routen/Endpoints gehängt werden.
- `BaseModel`: Basisklasse von Pydantic für Datenmodelle, übernimmt Validierung, Parsing und Serialisierung von Daten.
- `EmailStr`: Spezieller Pydantic‑Typ, der sicherstellt, dass ein String eine gültige E‑Mail‑Adresse darstellt (Regex‑basierte Prüfung).
- `validator`: Dekorator, um eigene Validierungsfunktionen für einzelne Felder in Pydantic‑Modellen zu definieren.
- `Optional`: Typ aus `typing` für optionale Felder (wird im gezeigten Code zwar importiert, aber nicht verwendet).
- `datetime`: Datums‑ und Zeittyp aus der Standardbibliothek, wird für Zeitstempel wie `created_at` verwendet.
- `app = FastAPI()`: Erzeugt die FastAPI‑Instanz. Diese Instanz wird von einem ASGI‑Server (z.B. uvicorn) gestartet und verarbeitet anschließend HTTP‑Anfragen.

---

## 2. Pydantic-Basismodell: `UserBase`

```python
class UserBase(BaseModel):
    """Base User Model"""
    username: str
    email: EmailStr

    @validator('username')
    def username_alphanumeric(cls, v):
        assert v.isalnum(), 'must be alphanumeric'
        return v
```

### Aufgabe von `UserBase`

- `UserBase` erbt von `BaseModel` und definiert zwei Felder:
  - `username: str`
  - `email: EmailStr`
- Dieses Modell dient als **gemeinsame Basis** für mehrere andere User‑Modelle (`UserCreate`, `UserResponse`), um Code‑Duplikation zu vermeiden (DRY‑Prinzip).

### E-Mail-Validierung

- `email: EmailStr` bedeutet:
  - Pydantic prüft beim Erzeugen des Modells, ob der Wert eine formal korrekte E‑Mail‑Adresse ist.
  - Wenn nicht, wird eine Validierungs‑Exception ausgelöst, die FastAPI in eine HTTP‑Antwort mit Statuscode 422 (Unprocessable Entity) umwandelt.

### Custom Validator für `username`

```python
@validator('username')
def username_alphanumeric(cls, v):
    assert v.isalnum(), 'must be alphanumeric'
    return v
```

- Der Dekorator `@validator('username')` markiert die Methode als Validierungsfunktion für das Feld `username`.
- Parameter:
  - `cls`: die Modell‑Klasse (`UserBase`).
  - `v`: der zu validierende Wert für `username`.
- `v.isalnum()` prüft, ob der String **nur** aus Buchstaben und Ziffern besteht:
  - Erlaubt sind z.B. `User123`, `Alice`, `Bob42`.
  - Nicht erlaubt sind Leerzeichen, Sonderzeichen, Umlaute etc. (`"user name"`, `"user!"` würden scheitern).
- `assert v.isalnum(), 'must be alphanumeric'`:
  - Wenn die Bedingung `False` ist, wird ein `AssertionError` mit der Meldung `'must be alphanumeric'` ausgelöst.
  - Pydantic fängt diesen Fehler ab und erzeugt daraus einen strukturierten Validierungsfehler.
- `return v` gibt den (geprüften) Wert zurück, damit er im Modell gespeichert werden kann.

**Ergebnis:** Jeder Versuch, ein `UserBase` (oder davon abgeleitete Modelle) mit nicht‑alphanumerischem `username` zu erzeugen, führt zu einer Validierungs‑Exception.

---

## 3. Model für User-Erstellung: `UserCreate`

```python
class UserCreate(UserBase):
    """Model für User Creation"""
    password: str
```

- `UserCreate` erbt von `UserBase`, d.h. es enthält:
  - `username`
  - `email`
- Zusätzlich definiert es:
  - `password: str`
- Dieses Modell ist für **Eingabedaten** gedacht, wenn ein User neu angelegt wird.
- Typischer Ablauf bei einer HTTP‑POST‑Anfrage an den passenden Endpoint:
  - Der JSON‑Body der Anfrage wird von FastAPI eingelesen.
  - FastAPI erzeugt daraus ein `UserCreate`‑Objekt.
  - Währenddessen:
    - Wird die E‑Mail validiert.
    - Wird geprüft, ob `username` alphanumerisch ist.
    - Wird geprüft, ob `password` vorhanden und vom Typ `str` ist.

Wichtig in der Praxis:

- Das Passwort würde später **nicht** im Klartext gespeichert, sondern gehasht.
- Für die Response sollte das Passwort **nie** zurückgegeben werden, daher ist es in `UserResponse` nicht enthalten.

---

## 4. Model für API-Antworten: `UserResponse`

```python
class UserResponse(UserBase):
    """Model für API Response"""
    id: int
    created_at: datetime

    class Config:
        orm_mode = True  # Kompatibilität mit ORM
```

- `UserResponse` erbt ebenfalls von `UserBase`, enthält also:
  - `username`
  - `email`
- Zusätzlich:
  - `id: int`
  - `created_at: datetime`

### Zweck von `UserResponse`

- Dieses Modell ist für **Ausgabedaten** (Responses) gedacht.
- Es repräsentiert den User so, wie er nach außen über die API sichtbar sein soll:
  - `id`: Primärschlüssel aus der Datenbank (z.B. Auto‑Increment‑ID).
  - `created_at`: Zeitstempel der Erstellung (z.B. vom DB‑ORM gesetzt).
  - Kein `password`, da dieses niemals an den Client zurückgegeben werden sollte.

### `orm_mode = True`

```python
class Config:
    orm_mode = True  # Kompatibilität mit ORM
```

- Pydantic kann Modelle standardmäßig gut aus `dict`s konstruieren.
- Mit `orm_mode = True` kann Pydantic zusätzlich aus ORM‑Objekten (z.B. SQLAlchemy‑Instanzen) lesen.
- Statt `obj["id"]` etc. nutzt Pydantic dann Attribute wie `obj.id`, `obj.username`, `obj.email`.
- Dadurch kannst du im Endpoint direkt ein ORM‑Objekt zurückgeben, und FastAPI/Pydantic wandeln es automatisch in ein `UserResponse`‑Schema und dann in JSON um.

---

## 5. Service-Schicht: `UserService`

```python
class UserService:
    """Service-Klasse für Business Logic"""

    def __init__(self, db):
        self.db = db

    def create_user(self, user_data: UserCreate):
        # Business logic
        return self.db.save(user_data)

    def get_user(self, user_id: int):
        return self.db.get(user_id)
```

### Rolle der Service-Klasse

- `UserService` kapselt die **Business‑Logik** für User‑Operationen.
- Ziel: Die Logik von HTTP/Framework zu trennen:
  - Der Service weiß nichts von Requests, Response‑Models oder Routen.
  - Er kümmert sich nur um fachliche Prozesse (User anlegen, User holen, etc.).

### Konstruktor und `db`

```python
def __init__(self, db):
    self.db = db
```

- `db` ist eine Abstraktion über die Datenbank, z.B.:
  - eine ORM‑Session,
  - ein Repository‑Objekt,
  - oder eine selbst gebaute Klasse mit `save()` und `get()`‑Methoden.
- Durch diese Konstruktion entsteht **lose Kopplung**:
  - `UserService` hängt nicht von einer globalen Variablen oder einer konkreten Implementierung ab.
  - Für Tests kannst du z.B. ein Fake‑DB‑Objekt injizieren.

### `create_user`-Methode

```python
def create_user(self, user_data: UserCreate):
    # Business logic
    return self.db.save(user_data)
```

- Erwartet ein `UserCreate`‑Objekt, das bereits validiert ist.
- Hier würde in der Praxis typischerweise passieren:
  - Passwort hashen (`hash_password(user_data.password)`).
  - User‑Objekt fürs ORM erzeugen.
  - In der DB speichern.
- Das Beispiel ist vereinfacht und ruft direkt `self.db.save(user_data)` auf.
- Rückgabewert sollte ein Objekt sein, das mit `UserResponse` kompatibel ist (z.B. ein ORM‑User mit `id`, `username`, `email`, `created_at`).

### `get_user`-Methode

```python
def get_user(self, user_id: int):
    return self.db.get(user_id)
```

- Holt einen User anhand der ID aus der Datenbank.
- Auch hier wird nur die Fachlogik abgebildet; Fehlerbehandlung (z.B. „User nicht gefunden“) könnte hier oder im Endpoint erfolgen.

---

## 6. API-Endpoint mit Dependency Injection

```python
@app.post("/users/", response_model=UserResponse)
async def create_user(user: UserCreate, 
                     service: UserService = Depends(get_service)):
    """API Endpoint mit Dependency Injection"""
    return service.create_user(user)
```

### Dekorator: HTTP-Methode und Route

```python
@app.post("/users/", response_model=UserResponse)
```

- Registriert einen POST‑Endpoint unter der URL `/users/`.
- `response_model=UserResponse` bedeutet:
  - Der Rückgabewert der Funktion wird von FastAPI mithilfe des `UserResponse`‑Pydantic‑Modells validiert und in JSON serialisiert.
  - Felder, die nicht im Modell vorhanden sind, werden entfernt.
  - Typkonvertierungen (z.B. `datetime` → ISO‑String) werden automatisch gemacht.

### Funktionsparameter: `user: UserCreate`

```python
async def create_user(user: UserCreate, ...
```

- FastAPI erkennt am Typ `UserCreate`, dass dieses Argument aus dem **Body** der HTTP‑Anfrage kommen soll.
- Ablauf:
  - JSON‑Body wird eingelesen.
  - Pydantic erstellt ein `UserCreate`‑Objekt und validiert:
    - Pflichtfelder, Typen, E‑Mail‑Adresse und alphanumerischer Username.
- Bei Validierungsfehlern:
  - Antwort mit HTTP‑Status 422 und detaillierter Fehlerbeschreibung.

### Dependency Injection: `service: UserService = Depends(get_service)`

```python
service: UserService = Depends(get_service)
```

- `Depends(get_service)` sagt dem Framework:
  - „Um diese Funktion aufzurufen, musst du zuvor `get_service()` ausführen und dessen Rückgabewert hier als Argument `service` einsetzen.“
- `get_service` ist in deinem Snippet nicht gezeigt, typischerweise sähe es so aus:

```python
from fastapi import Depends

def get_db():
    # z.B. DB-Session erzeugen oder holen
    return db_session

def get_service(db = Depends(get_db)):
    return UserService(db=db)
```

- Damit entsteht eine Kette von Abhängigkeiten:
  - Der Endpoint hängt von `UserService`.
  - `UserService` hängt von `db`.
  - `db` wird über `get_db` bereitgestellt.
- Dieses Muster nennt man **Dependency Injection**:
  - Die Funktion deklariert nur, *was* sie braucht (`UserService`).
  - Das Framework kümmert sich darum, *wie* das bereitgestellt wird (über die Dependency‑Funktionen).

Vorteile:

- Bessere Testbarkeit (Services/DB lassen sich leicht mocken).
- Weniger globale Zustände, klar definierte Abhängigkeiten.
- Saubere Trennung zwischen Web‑Schicht und Business‑Logik.

### Funktionskörper

```python
return service.create_user(user)
```

- `user` ist ein bereits validiertes `UserCreate`‑Objekt.
- `service.create_user(user)` führt die Business‑Logik aus:
  - Speichern des Users in der Datenbank.
  - Rückgabe des gespeicherten User‑Objekts (z.B. inkl. `id` und `created_at`).
- FastAPI nimmt das zurückgegebene Objekt und wandelt es mithilfe des `UserResponse`‑Modells in eine JSON‑Antwort um:
  - Nur `id`, `username`, `email`, `created_at` werden ausgegeben.
  - Sensible Felder wie `password` werden nicht zurückgegeben, da sie im Response‑Modell nicht existieren.

---

## 7. Gesamtarchitektur in Kurzform

- **Datenmodelle (Pydantic)**:
  
  - `UserBase`: Basis mit `username` und `email` sowie Custom‑Validator für `username`.
  - `UserCreate`: Input‑Modell für User‑Erstellung (`UserBase` + `password`).
  - `UserResponse`: Output‑Modell für API‑Antworten (`UserBase` + `id`, `created_at`, `orm_mode`).

- **Service-Schicht (`UserService`)**:
  
  - Kapselt Business‑Logik (User speichern/holen).
  - Arbeitet mit einer injizierten DB‑Abhängigkeit.
  - Unabhängig von HTTP/JSON/Framework.

- **Endpoint-Schicht (FastAPI-Routen)**:
  
  - Definiert HTTP‑Methoden und Pfade (`@app.post("/users/")`).
  - Deklariert Request‑Body über Typ‑Annotation (`user: UserCreate`).
  - Deklariert Abhängigkeiten über `Depends` (`service: UserService = Depends(get_service)`).
  - Gibt Business‑Ergebnis zurück, das automatisch gegen `response_model` validiert und in JSON serialisiert wird.

Diese Trennung macht den Code gut testbar, wartbar und klar strukturiert:  
Validierung (Pydantic) – Business‑Logik (Service) – API‑Layer (FastAPI‑Endpoints).

```
</details>

```python
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, validator
from typing import Optional
from datetime import datetime

app = FastAPI()

# Pydantic Model (Data Validation)
class UserBase(BaseModel):
    """Base User Model"""
    username: str
    email: EmailStr

    @validator('username')
    def username_alphanumeric(cls, v):
        assert v.isalnum(), 'must be alphanumeric'
        return v

class UserCreate(UserBase):
    """Model für User Creation"""
    password: str

class UserResponse(UserBase):
    """Model für API Response"""
    id: int
    created_at: datetime

    class Config:
        orm_mode = True  # Kompatibilität mit ORM

# Dependency Injection (OOP Konzept)
class UserService:
    """Service-Klasse für Business Logic"""

    def __init__(self, db):
        self.db = db

    def create_user(self, user_data: UserCreate):
        # Business logic
        return self.db.save(user_data)

    def get_user(self, user_id: int):
        return self.db.get(user_id)

@app.post("/users/", response_model=UserResponse)
async def create_user(user: UserCreate, 
                     service: UserService = Depends(get_service)):
    """API Endpoint mit Dependency Injection"""
    return service.create_user(user)
```

<details>
  <summary>OOP in den weiteren Frameworks</summary>

### 4.3 OOP in JavaScript/TypeScript (Node.js, React, Angular)

**JavaScript Klassen (ES6+):**

```javascript
class User {
    // Private field (ES2022)
    #password;

    constructor(username, email, password) {
        this.username = username;
        this.email = email;
        this.#password = password;
    }

    // Getter
    get displayName() {
        return `@${this.username}`;
    }

    // Method
    authenticate(inputPassword) {
        return this.#password === inputPassword;
    }

    // Static method
    static validateEmail(email) {
        return email.includes('@');
    }
}

// Inheritance
class AdminUser extends User {
    constructor(username, email, password, permissions) {
        super(username, email, password);
        this.permissions = permissions;
    }

    hasPermission(permission) {
        return this.permissions.includes(permission);
    }
}
```

**OOP in Node.js (Express mit TypeScript):**

```typescript
import { Request, Response, NextFunction } from 'express';

// Interface (TypeScript)
interface IUserRepository {
    findById(id: number): Promise<User | null>;
    save(user: User): Promise<User>;
}

// Abstract Class
abstract class BaseController {
    protected abstract handleRequest(
        req: Request, 
        res: Response
    ): Promise<void>;

    async execute(req: Request, res: Response, next: NextFunction) {
        try {
            await this.handleRequest(req, res);
        } catch (error) {
            next(error);
        }
    }
}

// Concrete Implementation
class UserController extends BaseController {
    constructor(private userRepository: IUserRepository) {
        super();
    }

    protected async handleRequest(
        req: Request, 
        res: Response
    ): Promise<void> {
        const userId = parseInt(req.params.id);
        const user = await this.userRepository.findById(userId);

        if (!user) {
            res.status(404).json({ error: 'User not found' });
            return;
        }

        res.json(user);
    }
}

// Dependency Injection Container
class Container {
    private services = new Map();

    register<T>(name: string, instance: T): void {
        this.services.set(name, instance);
    }

    resolve<T>(name: string): T {
        return this.services.get(name);
    }
}
```

**OOP in React (Class Components vs. Functional):**

```typescript
import React, { Component } from 'react';

// Class Component (klassischer OOP-Ansatz)
class UserProfileClass extends Component<
    { userId: number }, 
    { user: User | null }
> {
    state = {
        user: null
    };

    async componentDidMount() {
        const user = await this.fetchUser();
        this.setState({ user });
    }

    async fetchUser() {
        const response = await fetch(
            `/api/users/${this.props.userId}`
        );
        return response.json();
    }

    render() {
        const { user } = this.state;
        return user ? 
            <div>{user.username}</div> : 
            <div>Loading...</div>;
    }
}

// Functional Component (moderner Ansatz mit Hooks)
import { useState, useEffect } from 'react';

const UserProfileFunction: React.FC<{ userId: number }> = 
    ({ userId }) => {
    const [user, setUser] = useState<User | null>(null);

    useEffect(() => {
        const fetchUser = async () => {
            const response = await fetch(`/api/users/${userId}`);
            const data = await response.json();
            setUser(data);
        };

        fetchUser();
    }, [userId]);

    return user ? 
        <div>{user.username}</div> : 
        <div>Loading...</div>;
};
```

**OOP in Angular:**

Angular ist stark OOP-orientiert mit Decorators und Dependency Injection:

```typescript
import { Component, OnInit, Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

// Service (Injectable Class)
@Injectable({
    providedIn: 'root'
})
class UserService {
    private apiUrl = '/api/users';

    constructor(private http: HttpClient) {}

    getUser(id: number): Observable<User> {
        return this.http.get<User>(`${this.apiUrl}/${id}`);
    }

    createUser(user: UserCreate): Observable<User> {
        return this.http.post<User>(this.apiUrl, user);
    }
}

// Component (Class with Decorator)
@Component({
    selector: 'app-user-profile',
    template: `
        <div *ngIf="user">
            <h2>{{ user.username }}</h2>
            <p>{{ user.email }}</p>
        </div>
    `
})
class UserProfileComponent implements OnInit {
    user: User | null = null;

    // Dependency Injection im Constructor
    constructor(
        private userService: UserService,
        private route: ActivatedRoute
    ) {}

    ngOnInit(): void {
        const userId = this.route.snapshot.params['id'];
        this.userService.getUser(userId).subscribe(
            user => this.user = user
        );
    }
}
```

</details>
### 4.4 OOP Design Patterns in Web-Frameworks

**Wichtige Design Patterns:**

| Pattern              | Beschreibung                   | Framework        |
| -------------------- | ------------------------------ | ---------------- |
| MVC                  | Trennung Model-View-Controller | Django, Angular  |
| Dependency Injection | Loose Coupling durch DI        | Angular, FastAPI |
| Repository Pattern   | Abstraction von Data Access    | Alle             |
| Factory Pattern      | Objekt-Erstellung              | Alle             |
| Singleton            | Eine Instanz global            | Node.js Services |
| Observer             | Event-basierte Kommunikation   | React (useState) |
| Decorator            | Funktionalität erweitern       | Angular, Python  |

*Tabelle 4: OOP Design Patterns in Web-Frameworks*

---
</details>
## 5. Empfohlener Stack - React + FastAPI

### 5.1 Warum diese Kombination?

Die Kombination von React (Frontend) und FastAPI (Backend) bietet optimale Voraussetzungen für moderne Webanwendungen:

**Technische Synergien:**

- **Type Safety:** TypeScript (React) + Python Type Hints (FastAPI)
- **Automatische Dokumentation:** FastAPI generiert OpenAPI, React kann dies nutzen
- **Async Performance:** Beide unterstützen asynchrone Operationen optimal
- **Modern:** Beide sind moderne, zukunftssichere Technologien
- **Lernkurve:** Beide haben moderate Einstiegshürden

**Geschäftliche Vorteile:**

- **Flexibilität:** Frontend und Backend unabhängig deploybar
- **Skalierbarkeit:** Horizontal skalierbar durch API-Architektur
- **Talent Pool:** Große Verfügbarkeit an React- und Python-Entwicklern
- **Kosteneffizienz:** Open Source ohne Lizenzkosten
- **Wartbarkeit:** Klare Trennung, einfache Wartung

### 5.2 Job-Relevanz und Markttrends 2026

**React Job Market:**

- React erscheint in ~75% der Frontend Job-Anzeigen[11]
- Durchschnittliches Jahresgehalt: €60.000 - €90.000 (Deutschland)
- Trend: Stabil bis wachsend, besonders mit TypeScript
- Anforderungen: Zunehmend Full-Stack mit Backend-Kenntnissen

**FastAPI Job Market:**

- FastAPI Stellenanzeigen: +26% Jahr-zu-Jahr Wachstum (UK)[14]
- Durchschnittliches Jahresgehalt: €65.000 - €95.000 (Deutschland)
- Trend: Stark wachsend, besonders im AI/ML Bereich
- Anforderungen: Oft kombiniert mit Data Science Skills

**Kombinierte Skills:**

Die Kombination React + FastAPI + Python wird zunehmend nachgefragt für:

- AI-powered Anwendungen
- Data-intensive Dashboards
- Modern SaaS Products
- Microservices-Architekturen

##### Marktrelevanz und Karrierechancen in der DACH-Region

Die Nachfrage nach Entwicklern, die sowohl Python als auch moderne
JavaScript-Frameworks beherrschen, ist im Jahr 2026 auf einem
historischen Höchststand. In der DACH-Region, insbesondere im Tech-Hub Wien, zeigen sich deutliche Trends:

- **Vielseitigkeit:** Unternehmen suchen nicht mehr nur "Frontend-Entwickler",
   sondern Full-Stack-Profis, die in der Lage sind, eine KI-Logik in
   Python (via FastAPI) zu schreiben und diese in einem React-Dashboard
   zu visualisieren.

- **Wirtschaftszweige:** Besonders stark ist die Nachfrage in den Sektoren E-Commerce,
   Fintech und Gesundheitswesen, wo Echtzeit-Datenverarbeitung und
   Sicherheit essenziell sind.

- **Gehaltsgefüge:** Die Gehälter spiegeln die Komplexität des Stacks wider. In Wien
   erzielen Junior-Entwickler Einstiegsgehälter von ca. 50.000 €,
   während erfahrene Senior-Engineers oder Architekten Vergütungen
   von über 75.000 € erreichen können.

|                                 |               |                              |                                                                     |
| ------------------------------- | ------------- | ---------------------------- | ------------------------------------------------------------------- |
| **Rolle**                       | **Erfahrung** | **Gehaltsspanne<br> (Wien)** | **Fokus**                                                           |
| Junior<br> Full-Stack           | 0-2 Jahre     | 49.000 € -<br> 55.000 €      | Umsetzung<br> von UI-Komponenten, einfache API-Endpunkte            |
| Mid-Level<br> Developer         | 2-5 Jahre     | 58.000 € -<br> 68.000 €      | Architektur-Design,<br> Performance-Optimierung, Tests              |
| Senior<br> Engineer / Architect | 5+ Jahre      | 75.000 € -<br> 95.000 €      | System-Design,<br> Sicherheit, Teamleitung, Cloud-Native Strategien |

### 5.3 Architektur-Überblick

![](/home/albert/.var/app/com.github.marktext.marktext/config/marktext/images/2026-02-27-16-28-18-image.png)

*Abbildung 2: React + FastAPI Architektur mit API-Kommunikation*

**Kommunikationsfluss:**

1. User interagiert mit React UI
2. React sendet HTTP Request an FastAPI
3. FastAPI validiert Request (Pydantic)
4. Business Logic wird ausgeführt
5. Datenbank-Operationen (wenn nötig)
6. Response wird zurück an React gesendet
7. React aktualisiert UI (State Update)

---

## Referenzen

[1] Techelopment. (2025). Web Application Architecture: Front-end, Middleware and Back-end. *Dev.to*. https://dev.to/techelopment/web-application-architecture-front-end-middleware-and-back-end-2ld7

[2] Index.dev. (2024). Understanding Backend vs. Frontend APIs: Roles, Functions & Technology. *Index Blog*. https://www.index.dev/blog/backend-vs-frontend-api-differences

[3] Second Talent. (2026). FastAPI vs Node.js: Usage, Speed and Popularity in 2026. *Second Talent Resources*. https://www.secondtalent.com/resources/fastapi-vs-node-js-usage-speed-and-popularity/

[4] Second Talent. (2026). FastAPI vs Node.js: Usage, Speed and Popularity in 2026. *Second Talent Resources*. https://www.secondtalent.com/resources/fastapi-vs-node-js-usage-speed-and-popularity/

[5] YouTube Performance Benchmarks. (2025). Performance Benchmarks: Django vs FastAPI vs Flask. *YouTube*. https://www.youtube.com/watch?v=lH7MguulaKY

[6] Apidog. (2024). FastAPI vs Django Performance Comparison. *Apidog Blog*. https://apidog.com/blog/fast-api-vs-django/

[7] YouTube Performance Benchmarks. (2025). Performance Benchmarks: Django vs FastAPI vs Flask. *YouTube*. https://www.youtube.com/watch?v=lH7MguulaKY

[8] JetBrains. (2026). Which Is the Best Python Web Framework: Django, Flask, or FastAPI? *PyCharm Blog*. https://blog.jetbrains.com/pycharm/2025/02/django-flask-fastapi/

[9] Weisetech. (2026). React vs Angular: Choose the Right Framework for 2026. *Weisetech*. https://www.weisetech.com/react-vs-angular-framework-comparison-guide/

[10] Discrete Logix. (2026). React vs Angular: Which Framework Should You Choose in 2026. *Discrete Logix*. https://www.discretelogix.com/react-vs-angular/

[11] Nucamp. (2026). Most In-Demand Full Stack Skills in 2026 (React, Node, TypeScript, and Beyond). *Nucamp Blog*. https://www.nucamp.co/blog/most-in-demand-full-stack-skills-in-2026-react-node-typescript-and-beyond

[12] Strapi. (2025). React Vs. Angular: Ecosystem and Framework Comparison. *Strapi Blog*. https://strapi.io/blog/react-vs-angular-framework-comparison

[13] Discrete Logix. (2026). React vs Angular: Which Framework Should You Choose in 2026. *Discrete Logix*. https://www.discretelogix.com/react-vs-angular/

[14] IT Jobs Watch. (2026). FastAPI Job Trends, Salaries & Related Skills. *IT Jobs Watch UK*. https://www.itjobswatch.co.uk/jobs/uk/fastapi.do