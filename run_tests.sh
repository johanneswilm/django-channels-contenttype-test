#!/bin/bash

# Django Channels ContentType Test Runner
# This script sets up the environment and runs the tests

set -e

echo "==================================="
echo "Django Channels ContentType Test"
echo "==================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Creating one..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Run migrations
echo "Running migrations..."
python manage.py makemigrations testapp
python manage.py migrate
echo "✓ Migrations complete"
echo ""

# Run tests
echo "==================================="
echo "Running tests..."
echo "==================================="
python manage.py test testapp.tests.ContentTypeCacheTestCase -v 2

echo ""
echo "==================================="
echo "Tests complete!"
echo "==================================="