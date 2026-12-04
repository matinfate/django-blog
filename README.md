# django-blog — وبلاگ شخصی

وبلاگ شخصی من با Django — پروژه‌ای برای تمرین عمیقِ مفاهیمِ وب: ORM، فرم‌ها، مهاجرت‌ها، دیتابیسِ عملیاتی و Docker.

## امکانات
- لیست پست‌ها با صفحه‌بندی و جست‌وجو در عنوان و متن
- صفحه جزئیات با تاریخ و ساعت شمسی (Asia/Tehran)
- ایجاد پست با ModelForm و اعتبارسنجیِ دولایه (مرورگر + سرور)
- پنل مدیریت فارسی و راست‌به‌چپ
- PostgreSQL داخل Docker با docker-compose

## فناوری‌ها
- Python / Django 5.2
- PostgreSQL 17
- psycopg 3
- jdatetime برای تاریخ شمسی

## راه‌اندازی محلی
```powershell
# ۱) محیط مجازی و بسته‌ها
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# ۲) اجرای دیتابیس
docker compose up -d

# ۳) مهاجرت‌ها و کاربر ادمین
python manage.py migrate
python manage.py createsuperuser

# ۴) اجرا
python manage.py runserver
```

سپس `http://127.0.0.1:8000` را باز کنید.

---
ساخته‌شده توسط [Matin Fatemi](https://github.com/matinfate)
