@echo off
echo =========================================
echo  Portfolio Django Setup (Windows)
echo =========================================

echo [1/4] Installing Django and Pillow...
pip install django pillow

echo.
echo [2/4] Creating database and running migrations...
python manage.py makemigrations portfolio
python manage.py migrate

echo.
echo [3/4] Creating admin user...
echo  You will now set your admin username and password.
echo  Use these to log in at http://127.0.0.1:8000/admin/
echo.
python manage.py createsuperuser

echo.
echo [4/4] Done!
echo =========================================
echo  Setup complete!
echo =========================================
echo.
echo  Now run:        python manage.py runserver
echo  Portfolio:      http://127.0.0.1:8000/
echo  Admin panel:    http://127.0.0.1:8000/admin/
echo  Certificates:   http://127.0.0.1:8000/certificates/
echo.
pause
