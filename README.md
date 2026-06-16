# 📚 Library Management API

**API مدیریت کتابخانه** ساخته شده با **FastAPI**

---

## 🌐 Demo (Swagger UI)

![Swagger UI](https://github.com/ehsan6793/library_project/blob/main/screenshots/swagger.png)

---

## ✨ ویژگی‌ها

- مدیریت کامل Authors (نویسندگان)
- مدیریت Categories (دسته‌بندی‌ها)
- مدیریت Books (کتاب‌ها)
- CRUD کامل برای تمام موجودیت‌ها
- مستندسازی خودکار با Swagger UI
- ساخته شده با FastAPI + SQLAlchemy + SQLite

---

## 🛠️ تکنولوژی‌ها

- **Backend**: FastAPI
- **Database**: SQLAlchemy + SQLite
- **Documentation**: Swagger UI + ReDoc
- **Python**: 3.8+

---

## 🚀 نحوه اجرا

### پیش‌نیازها
- Python 3.8 یا بالاتر
- pip

### نصب و اجرا

```bash
# ۱. کلون کردن پروژه
git clone https://github.com/ehsan6793/library_project.git
cd library_project

# ۲. ایجاد محیط مجازی
python -m venv venv
venv\Scripts\activate    # در ویندوز
# source venv/bin/activate  # در لینوکس/macOS

# ۳. نصب وابستگی‌ها
pip install -r requirements.txt

# ۴. اجرا کردن سرور
uvicorn main:app --reload