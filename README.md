# 📦 ORDERMANAGEMENT-API 
A simple Order Management REST API built using Django and Django REST Framework, implementing role-based access control, JWT authentication, and nested order creation.


## 🛠️ Setup Instructions


1. **Clone the Repository**
   
   ```bash
   git clone https://github.com/Alan6282/OrderManagement-API.git
   cd OrderManagement-API
   ```

2. **Create Virtual Environment**
   ```powershell
   # Windows PowerShell
   python -m venv env
   ```
   ```bash
   # macOS/Linux
   python3 -m venv env
   ```

3. **Activate Virtual Environment**
   ```powershell
   # Windows PowerShell
   .\env\Scripts\activate
   ```
   ```bash
   # macOS/Linux
   source env/bin/activate
   ```

4. **Install Dependencies**
   ```powershell
   # Windows PowerShell
   pip install -r requirements.txt
   ```
   ```bash
   # macOS/Linux
   pip install -r requirements.txt
   ```

5. **Make Migrations**
   ```powershell
   # Windows PowerShell
   python manage.py makemigrations
   python manage.py migrate
   ```
   ```bash
   # macOS/Linux
   python3 manage.py makemigrations
   python3 manage.py migrate
   ```


6. **Create Superuser** 
   ```powershell
   # Windows PowerShell
   python manage.py createsuperuser
   ```
   ```bash
   # macOS/Linux
   python3 manage.py createsuperuser
   ```
   Follow the prompts to create an admin user.

7. **Run Development Server**
   ```powershell
   # Windows PowerShell
   python manage.py runserver
   ```
   ```bash
   # macOS/Linux
   python3 manage.py runserver
   ```



The API will be available at `http://127.0.0.1:8000/`


## API Endpoints 


##  🔐 JWT Authentication

The API implements JWT (JSON Web Token) authentication using `djangorestframework-simplejwt` for secure user authentication:

- **Token Types**
  - **Access Token**: Short-lived token (60 minutes) for API access
  - **Refresh Token**: Long-lived token (7 days) for obtaining new access tokens & logout


-------


### 👤 User APIs


### 1. ➕ Register User (Customer)

`POST /api/users/register/`

Request

```json
{
  "username": "john",
  "password": "password123",
  "confirm_password":"password123"
}
```

Response 

```json
{
    "id": 2,
    "username": "john",
    "refresh": "refresh_token",
    "access": "access_token"
}
```


### 🔐 Login User


Request 

`POST /api/users/login/`

```json
{
      "username": "john",
      "password": "password123"
}
```

Response 

```json
{
     "refresh": "refresh_token",
    "access": "access_token"
}
```

### 🔄 Refresh Token

`POST /api/users/token/refresh/`


request 

```json 
{
    "refresh": "refresh_token",
}

```

Response 

```json 
{
    "access": "new_access_token",
    "refresh": "new_refresh_token"
}

```

### 🚪 Logout User

`POST /api/users/logout/`

`Headers`:Add the Access Token of the user in HTTP Header 

```http

Authorization: Bearer <access_token>

```


Request 

```json 
{
       "refresh":"refresh_token"
}

```

Reponse 


```json 
{
    "details": "Logout successful."
}

```

------


## 📦 Product APIs (Admin Only)

- Login as Admin with Admin Username and Password and get the access token


`Headers`: Add the Access Token of the **Admin** from Admin Login

```http

Authorization: Bearer <access_token>

```


### ➕ Create Product

------


`POST /api/products/`

Request 

```json 
{
  "name": "Laptop",
  "price": "55000.00",
  "stock": 10
}
```

Response 

```json 
{
    "id": 1,
    "name": "Laptop",
    "price": "55000.00",
    "stock": 10
}
```
------


### 📄 List Products(Public Endpoint)



`GET /api/products/`



Response 


```json 

 [
  {
    "id": 1,
    "name": "Laptop",
    "price": "55000.00",
    "stock": 10
  }
]

```

`GET /api/products/1`



Response 


```json 
[
  {
    "id": 1,
    "name": "Laptop",
    "price": "55000.00",
    "stock": 10
  }
]

```
------


### ✏️ Update Product (Admin Only)
-----


- Login as Admin with Admin Username and Password and get the access token 


`Headers`: Add the Access Token of **Admin** from the login of Admin User in Headers..

```http

Authorization: Bearer <access_token>

```

`PUT /api/products/1/`

Request 

`Updated the stocks to 19`

```json 
{
    "name": "Laptop",
    "price": "55000.00",
    "stock": 19
}
```

Response 

```json 
{
    "id": 1,
    "name": "Laptop",
    "price": "55000.00",
    "stock": 19
}
```

`PATCH /api/products/1/`

Request 

```json 
{
    "stock": 20
}
```


Response 

```json 
{
    "id": 1,
    "name": "Laptop",
    "price": "55000.00",
    "stock": 20
}

```


`DELETE /api/products/1/`


Response 

```json 
// Status: 204 No Content
// (Empty response body is correct for successful deletion)

```
------


## 🧾 Order APIs

------



## ➕ Create Order (Customer)

`Headers`:Add the Access Token of the user in HTTP Header 

```http

Authorization: Bearer <access_token>

```


`POST /api/orders/`


Request
- Make sure two or more products were created using **admin** 
- provide the product_id and quantity from the **public product endpoint**
```json 
{
  "items": [
    {
      "product_id": 2,
      "quantity": 2
    },
    {
      "product_id": 3,
      "quantity": 1
    }
  ]
}
```


Response 

```json 
{
    "id": 1,
    "user": 2,
    "customer_name": "john",
    "status": "PLACED",
    "items": [
        {
            "id": 1,
            "product": 2,
            "product_name": "Laptop",
            "quantity": 2,
            "price": "55000.00",
            "subtotal": "110000.00"
        },
        {
            "id": 2,
            "product": 3,
            "product_name": "Keyboard",
            "quantity": 1,
            "price": "1200.00",
            "subtotal": "1200.00"
        }
    ],
    "total_amount": 111200.0,
    "created_at": "2026-01-15T16:15:18.032691Z"
}
```

### 📄 List Orders

`Headers`:Add the Access Token of the user in HTTP Header 

```http

Authorization: Bearer <access_token>

```

Customer (own orders)

- Customer can see only their orders 

`GET /api/orders/`


Response 

```json
[
    {
        "id": 1,
        "user": 2,
        "customer_name": "john",
        "status": "PLACED",
        "items": [
            {
                "id": 1,
                "product": 2,
                "product_name": "Laptop",
                "quantity": 2,
                "price": "55000.00",
                "subtotal": "110000.00"
            },
            {
                "id": 2,
                "product": 3,
                "product_name": "Keyboard",
                "quantity": 1,
                "price": "1200.00",
                "subtotal": "1200.00"
            }
        ],
        "total_amount": 111200.0,
        "created_at": "2026-01-15T16:15:18.032691Z"
    }
]
```



Admin (all orders)

- Admin Can See All Orders made by all users 


`Headers`:Add the Access Token of the Admin in HTTP Header 

```http

Authorization: Bearer <access_token>

```

`GET /api/orders/`


```json 
[
    {
        "id": 1,
        "user": 2,
        "customer_name": "john",
        "status": "PLACED",
        "items": [
            {
                "id": 1,
                "product": 2,
                "product_name": "Laptop",
                "quantity": 2,
                "price": "55000.00",
                "subtotal": "110000.00"
            },
            {
                "id": 2,
                "product": 3,
                "product_name": "Keyboard",
                "quantity": 1,
                "price": "1200.00",
                "subtotal": "1200.00"
            }
        ],
        "total_amount": 111200.0,
        "created_at": "2026-01-15T16:15:18.032691Z"
    }
]
```


🔍 Retrieve Order Details


Customer-specific 


- Customers can only retrieve their own orders only

`Headers`:Add the Access Token of the user in HTTP Header 

```http

Authorization: Bearer <access_token>

```

`GET /api/orders/{id}/`


Response 


```json 
{
    "id": 1,
    "user": 2,
    "customer_name": "john",
    "status": "PLACED",
    "items": [
        {
            "id": 1,
            "product": 2,
            "product_name": "Laptop",
            "quantity": 2,
            "price": "55000.00",
            "subtotal": "110000.00"
        },
        {
            "id": 2,
            "product": 3,
            "product_name": "Keyboard",
            "quantity": 1,
            "price": "1200.00",
            "subtotal": "1200.00"
        }
    ],
    "total_amount": 111200.0,
    "created_at": "2026-01-15T16:15:18.032691Z"
}
```


Admin-specific 

- Admin can access any order


`Headers`:Add the Access Token of the Admin in HTTP Header 

```http

Authorization: Bearer <access_token>

```


`GET /api/orders/{id}/`





Response 

```json 
{
    "id": 1,
    "user": 2,
    "customer_name": "john",
    "status": "PLACED",
    "items": [
        {
            "id": 1,
            "product": 2,
            "product_name": "Laptop",
            "quantity": 2,
            "price": "55000.00",
            "subtotal": "110000.00"
        },
        {
            "id": 2,
            "product": 3,
            "product_name": "Keyboard",
            "quantity": 1,
            "price": "1200.00",
            "subtotal": "1200.00"
        }
    ],
    "total_amount": 111200.0,
    "created_at": "2026-01-15T16:15:18.032691Z"
}
```


✏️ Update Order Status (Admin Only)

`Headers`:Add the Access Token of the Admin in HTTP Header 

```http

Authorization: Bearer <access_token>

```


`PATCH /api/orders/{id}/`
- Admin Can Update the Order status into PLACED,SHIPPED,DELIVERED,CANCELLED ...


Request

```json 
{
 "status":"SHIPPED"
}

```


Response 

```json 
{
    "id": 1,
    "user": 2,
    "customer_name": "john",
    "status": "SHIPPED",
    "items": [
        {
            "id": 1,
            "product": 2,
            "product_name": "Laptop",
            "quantity": 2,
            "price": "55000.00",
            "subtotal": "110000.00"
        },
        {
            "id": 2,
            "product": 3,
            "product_name": "Keyboard",
            "quantity": 1,
            "price": "1200.00",
            "subtotal": "1200.00"
        }
    ],
    "total_amount": 111200.0,
    "created_at": "2026-01-15T16:15:18.032691Z"
}
```

❌ Delete Order


DELETE /api/orders/orders/{id}/


```json 

{
    "error": "Orders cannot be deleted. Use status update to cancel."
}

```

-------

### Project Structure 

------


```
📂 OrderManagement-API
┣ 📂 apps
┃ ┣ 📂 orders
┃ ┃ ┣ 📜 models.py        # Order & OrderItem database models
┃ ┃ ┣ 📜 serializers.py   # Read/write serializers for orders & items
┃ ┃ ┣ 📜 views.py         # OrderViewSet (create, list, update orders)
┃ ┃ ┣ 📜 permissions.py   # Customer vs Admin access control
┃ ┃ ┣ 📜 urls.py          # Order API routes (router-based)
┃ ┣ 📂 products
┃ ┃ ┣ 📜 models.py        # Product model (price, stock)
┃ ┃ ┣ 📜 serializers.py   # Product serializers
┃ ┃ ┣ 📜 views.py         # ProductViewSet (admin-only CRUD)
┃ ┃ ┣ 📜 permissions.py   # Admin-only product permissions
┃ ┃ ┣ 📜 urls.py          # Product API routes
┃ ┗ 📂 users
┃   ┣ 📜 models.py        # Uses Django built-in User model
┃   ┣ 📜 serializers.py   # Registration & authentication serializers
┃   ┣ 📜 views.py         # Register, login, logout, token refresh
┃   ┣ 📜 urls.py          # User authentication endpoints
┣ 📂 config
┃ ┣ 📜 settings.py        # Global project & DRF configuration
┃ ┣ 📜 urls.py            # Root URL configuration
┃ ┣ 📜 asgi.py            
┃ ┗ 📜 wsgi.py            
┣ 📜 manage.py            
┣ 📜 README.md            # Project documentation
┣ 📜 requirements.txt     # Python dependencies
┗ 📜 db.sqlite3           

```

### Recommended Tools:
- **Postman** - https://www.postman.com/
- **Thunder Client** (VS Code Extension)
- **curl** (Command Line)

### Quick Test Flow:
`````bash
# 1. Register a customer
POST /api/users/register/
{"username": "john", "password": "pass123", "confirm_password": "pass123"}

# 2. Login as admin (created via createsuperuser)
POST /api/users/login/
{"username": "admin", "password": "admin123"}

# 3. Create products (as admin)
POST /api/products/
Headers: Authorization: Bearer <admin_token>
{"name": "Laptop", "price": "999.99", "stock": 10}

# 4. Login as customer
POST /api/users/login/
{"username": "john", "password": "pass123"}

# 5. Create order (as customer)
POST /api/orders/
Headers: Authorization: Bearer <customer_token>
{"items": [{"product_id": 1, "quantity": 2}]}

# 6. View orders
GET /api/orders/
Headers: Authorization: Bearer <customer_token>
`````

---
