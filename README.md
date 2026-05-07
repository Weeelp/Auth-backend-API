# Auth-backend-API
auth_system/
│
├── manage.py
├── requirements.txt
├── README.md
├── .env
├── .env.example
├── .gitignore
│
├── config/
│   │
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── common/
│   │
│   ├── __init__.py
│   ├── constants.py
│   ├── exceptions.py
│   ├── responses.py
│   ├── permissions.py
│   ├── pagination.py
│   ├── validators.py
│   └── utils.py
│
├── auth/
│   │
│   ├── __init__.py
│   ├── urls.py
│   ├── views.py
│   ├── serializers.py
│   ├── services.py
│   ├── jwt_service.py
│   ├── password_service.py
│   ├── middleware.py
│   ├── exceptions.py
│   └── tests.py
│
├── users/
│   │
│   ├── __init__.py
│   ├── apps.py
│   ├── admin.py
│   ├── urls.py
│   ├── views.py
│   ├── serializers.py
│   ├── services.py
│   ├── repositories.py
│   ├── models.py
│   ├── tests.py
│   │
│   └── migrations/
│       │
│       ├── __init__.py
│       └── 0001_initial.py
│
├── permissions/
│   │
│   ├── __init__.py
│   ├── apps.py
│   ├── admin.py
│   ├── urls.py
│   ├── views.py
│   ├── serializers.py
│   ├── services.py
│   ├── repositories.py
│   ├── models.py
│   ├── tests.py
│   │
│   └── migrations/
│       │
│       ├── __init__.py
│       └── 0001_initial.py
│
├── business/
│   │
│   ├── __init__.py
│   ├── urls.py
│   ├── views.py
│   ├── services.py
│   ├── serializers.py
│   └── tests.py
│
├── docs/
│   │
│   ├── architecture.md
│   ├── auth_flow.md
│   ├── permission_system.md
│   └── api_examples.md
│
└── scripts/
    │
    ├── seed_roles.py
    ├── seed_permissions.py
    └── create_admin.py