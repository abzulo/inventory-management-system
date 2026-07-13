# Inventory Management System

## Overview

The Inventory Management System is a Flask-based REST API application developed for a small retail company.

The system allows administrators to manage inventory products through a REST API and command-line interface (CLI).

The application provides:

- Create inventory items
- View inventory items
- Update inventory information
- Delete inventory items
- Search product details using the OpenFoodFacts API

The project includes:

- Flask REST API
- CRUD operations
- External API integration
- CLI application
- Automated testing with pytest


---

# Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Flask | REST API framework |
| Requests | API communication |
| Pytest | Automated testing |
| OpenFoodFacts API | External product information |
| Git/GitHub | Version control |


---

# Project Structure

```
inventory-management/

│
├── app.py
├── inventory.py
├── openfoodfacts.py
├── cli.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── tests/
    ├── test_api.py
    ├── test_external_api.py
    └── test_cli.py
```


---

# Installation and Setup

## Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project folder:

```bash
cd inventory-management
```


---

## Create Virtual Environment

Create a virtual environment:

```bash
python3 -m venv venv
```


Activate the environment:

### Ubuntu/Linux

```bash
source venv/bin/activate
```


### Windows

```bash
venv\Scripts\activate
```


---

## Install Dependencies

Install required Python packages:

```bash
pip install -r requirements.txt
```


---

# Running the Flask API

Start the Flask server:

```bash
python3 app.py
```


The API will run at:

```
http://127.0.0.1:5000
```


---

# API Endpoints


## Home Route

### GET /

Checks that the API is running.

Example:

```
GET /
```


Response:

```json
{
    "message": "Inventory Management API is running"
}
```


---

# Inventory Routes


## Get All Inventory

### GET /inventory

Returns all inventory products.

Example:

```
GET /inventory
```


---

## Get Single Product

### GET /inventory/<id>

Returns a product using its ID.

Example:

```
GET /inventory/1
```


---

## Add Product

### POST /inventory

Creates a new inventory item.

Example request:

```json
{
    "barcode": "737628064502",
    "product_name": "Organic Almond Milk",
    "brand": "Silk",
    "price": 6.99,
    "stock": 15,
    "ingredients": "Water, almonds"
}
```


---

## Update Product

### PATCH /inventory/<id>

Updates an existing inventory item.

Example:

```
PATCH /inventory/1
```


Example request:

```json
{
    "stock": 50
}
```


---

## Delete Product

### DELETE /inventory/<id>

Removes an inventory item.

Example:

```
DELETE /inventory/1
```


---

# OpenFoodFacts API Integration


## Search Product

### GET /search/<barcode>

Fetches product information from OpenFoodFacts using a barcode.

Example:

```
GET /search/737628064502
```


Example response:

```json
{
    "barcode": "737628064502",
    "product_name": "Organic Almond Milk",
    "brand": "Silk",
    "ingredients": "Water, almonds"
}
```


---

# CLI Application


Run the CLI:

```bash
python3 cli.py
```


CLI Menu:

```
===============================
Inventory Management System
===============================

1. View Inventory
2. Add Product
3. Update Stock
4. Delete Product
5. Search OpenFoodFacts
6. Exit
```


CLI Features:

- View inventory products
- Add new products
- Update stock levels
- Delete products
- Search external product data


---

# Testing


Run the test suite:

```bash
pytest
```


Tests include:

- Flask API endpoints
- GET requests
- POST requests
- PATCH requests
- DELETE requests
- OpenFoodFacts API mocking
- CLI functionality


Example:

```
14 passed
```


---

# Git Management


Initialize repository:

```bash
git init
```


Create commits:

```bash
git add .

git commit -m "Completed inventory management system"
```


Connect GitHub repository:

```bash
git remote add origin YOUR_GITHUB_REPOSITORY_URL
```


Push project:

```bash
git push -u origin main
```


---

# Author

Abzulo