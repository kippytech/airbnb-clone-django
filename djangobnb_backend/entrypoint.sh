#!/bin/sh

if [ "$DATABASE" = "postgres" ] 
then
    echo "Check if database is running..."

    while ! nc -z $SQL_HOST $SQL_PORT; do
        sleep 0.1
    done

    echo "The database is up and running :-D"
fi

#python manage.py makemigrations
python manage.py migrate

exec "$@"

# #using postgres_isready as a better alternative
# #!/bin/sh
# set -e

# echo "Waiting for database..."

# # Prefer Postgres-native readiness check if available

# if [ -n "$SQL_HOST" ] && [ -n "$SQL_PORT" ]; then
# until pg_isready -h "$SQL_HOST" -p "$SQL_PORT" -U "$SQL_USER" > /dev/null 2>&1; do
# sleep 1
# done
# fi

# echo "Database is ready."

# echo "Running migrations..."
# python manage.py migrate --noinput

# echo "Collecting static files..."
# python manage.py collectstatic --noinput

# echo "Starting server..."

# exec "$@"

# #when you use docker healthcheck, need this only
# #!/bin/sh
# set -e

# python manage.py migrate --noinput
# python manage.py collectstatic --noinput

# exec "$@"