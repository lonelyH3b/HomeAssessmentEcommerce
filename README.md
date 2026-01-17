### Basic Ecommerce Application

Features:
1. Authentication with JWT
2. Admin user adding **Products**
3. User placing orders (Partial)

How to run this application.<br>
**Step1:** Clone this repo
```git clone https://github.com/lonelyH3b/HomeAssessmentEcommerce```

Then nevigate to the directory ```cd HomeAssessmentEcommerce```

**Stem2:** Create a virtual environment `python3 -m venv .venv`

Then activate it with `source .venv/bin/activate` on windows `.venv\Scripts\activate`

**Step3:** Install required libraries with:

```pip3 install -r requirements.txt```

**Step4:** Run migration commands:

```python3 ecommerce/manage.py makemigrations```

```python3 ecommerce/manage.py migrate```

**Step5:** Create superuser:

```python3 ecommerce/manage.py createsuperuser```

Enter username as `admin` email as `admin@example.com` and password.

**Step6:** Run the app with this command:

```python3 ecommerce/manage.py runserver```

The API endpoints are exposed in this link
https://www.postman.com/red-equinox-793833/workspace/new-ecommerce/request/27715805-d4f3fd9f-5ff2-4d07-8032-19f1987d9ffa?action=share&creator=27715805&ctx=documentation
