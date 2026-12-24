# teacher-api

O'qituvchining shaxsiy platformasi uchun backend (Django + DRF + PostgreSQL).

## Talablar

- Docker Desktop (ishga tushgan bo'lishi kerak)
- Git

Python lokal o'rnatilishi shart emas, hamma narsa konteynerda ishlaydi.

## Ishga tushirish

1. Reponi klonlang:

   ```bash
   git clone https://github.com/teachers-platform/teacher-api.git
   cd teacher-api
   git checkout develop
   ```

2. Sozlamalar faylini yarating:

   ```bash
   cp .env.example .env
   ```

   `.env` ichidagi `DJANGO_SECRET_KEY` va `POSTGRES_PASSWORD` ni o'zgartiring. `.env` faylini hech qachon commit qilmang.

3. Konteynerlarni ishga tushiring:

   ```bash
   docker compose up -d --build
   ```

4. Migratsiyalarni bajaring:

   ```bash
   docker compose exec web python manage.py migrate
   ```

5. Tekshiring:
   - Swagger hujjati: http://localhost:8000/api/docs/
   - Bazaga ulanish: `docker compose exec web python manage.py shell -c "from django.db import connection; print(connection.vendor)"` natijasi `postgresql` bo'lishi kerak.

## Foydali buyruqlar

```bash
docker compose ps              # konteynerlar holati
docker compose logs web -f     # web loglari
docker compose down            # to'xtatish
```

## Loyiha tuzilishi

## Ish tartibi

- Har bir o'zgarish alohida branchda: `feature/<issue>-qisqa-nom` yoki `fix/<issue>-qisqa-nom`.
- `develop` ga faqat PR orqali kiriladi.
- Commit yozuvi: `feat: ...`, `fix: ...`, `docs: ...`, `test: ...`, `refactor: ...`.
